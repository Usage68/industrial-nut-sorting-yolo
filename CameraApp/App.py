import sys
import Box
import time
from PySide6.QtCore import QTimer, Qt
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QMessageBox, QFileDialog
)
from PySide6.QtGui import QPixmap
from Main_window_ui import Ui_MainWindow
from setting_dialog import ClassifyDialog


class CameraApp(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()

        self.setupUi(self)

        self.setWindowTitle("App")

    
        self.camera = Box.Camera()
        self.plc =Box.Plc()
        self.classify = Box.Classify()
        self.classify_worker = None
        self.camera_worker = None

        self.timer = QTimer()
        self.reset_timer = QTimer()
        self.auto_cap_timer = QTimer()
        self.last_reset_time = time.time()

        self.setting_window = None

        self.setup_ui_elements()
        self.setup_events()
        self.setup_camera()
        self.setup_logging()
        self.update_widgets_status()

    def setup_ui_elements(self):
        # Alignment
        self.frame.setAlignment(Qt.AlignCenter)
        self.label_crop.setAlignment(Qt.AlignCenter)
    
        self.pushButton_stop_conveyor.setEnabled(False)
        self.label_status_conveyor.setText("OFF")

    def setup_events(self):
        #camera_event
        self.pushButton_start_camera.clicked.connect(self.start_camera)
        self.pushButton_stop_camera.clicked.connect(self.stop_camera)
        self.pushButton_change_camera.clicked.connect(self.next_camera)
        self.pushButton_capture.clicked.connect(self.capture_image)
        self.pushButton_auto_cap.clicked.connect(self.start_auto_capture)
        self.pushButton_stop_autocap.clicked.connect(self.stop_auto_capture)
        self.pushButton_start_record.clicked.connect(self.start_recording)
        self.pushButton_stop_record.clicked.connect(self.stop_recording)
        self.pushButton_save_folder.clicked.connect(self.select_save_folder)
        self.timer.timeout.connect(self.update_frame)

        #Plc events
        self.pushButton_connect_plc.clicked.connect(self.connect_plc)
        self.pushButton_disconnect_plc.clicked.connect(self.disconnect_plc)

        #Classify events
        self.pushButton_select_test_video.clicked.connect(self.select_video_path)
        self.pushButton_start_classify.clicked.connect(self.start_classify_auto)
        self.pushButton_stop_classify.clicked.connect(self.stop_classify_auto)
        self.pushButton_test_mode.clicked.connect(self.test_mode)
        self.pushButton_stop_test.clicked.connect(self.stop_test)
        self.pushButton_setting.clicked.connect(self.open_setting_window)
        self.reset_timer.timeout.connect(self.check_and_reset_safely)

        #conveyor
        self.pushButton_start_conveyor.clicked.connect(self.start_conveyor)
        self.pushButton_stop_conveyor.clicked.connect(self.stop_conveyor)

#----------------Camera Handle Methods------------------------

    def setup_camera(self):
            self.camera.available_camera_check(max_test=4)

    def _camera_handle(self) -> bool:
        if not self.camera.available_camera_id:
            QMessageBox.information(self, "Camera", "No available camera found.")
            return False
        try:
            self.camera.resolution = list(map(int, self.comboBox_resolution.currentText().split('x')))
            return True
        except ValueError:
            QMessageBox.warning(self, "Error", "Invalid resolution.")
            return False
        
    def start_camera(self):
        if not self._camera_handle():
            return
        if self.camera_worker and self.camera_worker.isRunning():
            print("Camera is already running, please wait...")
            return
        
        self.pushButton_start_camera.setEnabled(False)
        self.pushButton_start_camera.setText("Starting..")

        self.camera_worker = Box.CameraWorker(self.camera)
        self.camera_worker.finished.connect(self._on_camera_started)
        self.camera_worker.start()
        self.pushButton_stop_camera.setEnabled(True)

    def _on_camera_started(self, success: bool):
        self.pushButton_start_camera.setEnabled(True)
        self.pushButton_start_camera.setText("Start")
        if success:
            self.label_id_camera.setText(f"ID: {self.camera.index}")
            if self.timer.isActive():
                self.timer.stop()
            interval = 1000 / self.camera.fps if self.camera.fps > 0 else 30
            self.timer.start(interval)
            print("Camera opened successfully.")
        else:
            self.label_id_camera.setText("ID: -")
            QMessageBox.information(self, "Camera", "Camera not Available.")
        self.camera_worker = None

    def stop_camera(self):
        self.timer.stop()
        if self.camera_worker and self.camera_worker.isRunning():
            self.camera_worker.stop()
            self.camera_worker.wait()
            self.camera_worker = None
        
        self.camera.close()
        self.classify.classify_flag = False
        try:
            self.disconnect_plc()
        except:
            pass
        self.update_widgets_status()
        self.frame.setPixmap(QPixmap(1,1))
        QMessageBox.information(self, "Camera", "Camera stopped.")

    def next_camera(self):
        success = self.camera.next()
        if not success:
            return
        self.start_camera()
    
    def select_save_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select save folder:")
        if folder:
            self.camera.save_path = folder
            self.lineEdit_save_folder.setText(folder)

    def capture_image(self):
        if not self.camera.save_path:
            save_folder = self.lineEdit_save_folder.text()
            if not save_folder:
                QMessageBox.warning(self, "Error", "No Save folder selected.")
                return
            self.camera.save_path = save_folder
        self.camera.capture_flag = True

    def start_auto_capture(self):
        if not self.camera.save_path:
            save_folder = self.lineEdit_save_folder.text()
            if not save_folder:
                QMessageBox.warning(self, "Error", "No Save folder selected.")
                return
            self.camera.save_path = save_folder
        interval_ms = 1000  
        if not self.auto_cap_timer.isActive():
            self.auto_cap_timer.timeout.connect(self._set_auto_capture_flag)
            self.auto_cap_timer.start(interval_ms)

        self.update_widgets_status()
        print("[AutoCap] Started auto capture every 1s.")
        

    def stop_auto_capture(self):
        if self.auto_cap_timer.isActive():
            self.auto_cap_timer.stop()

        self.update_widgets_status()    
        print("[AutoCap] Stopped auto capture.")


    def _set_auto_capture_flag(self):
        if not self.classify.classify_flag:
            self.camera.auto_capture = True
    
    def start_recording(self):
        if not self.camera.save_path:
            save_folder = self.lineEdit_save_folder.text()
            if not save_folder:
                QMessageBox.warning(self, "Error", "No Save folder selected.")
                return
            self.camera.save_path = save_folder

        ret = self.camera.record()
        if not ret:
            QMessageBox.warning(self, "Error", "Camera not enabled or unable to record.")
            return
        
        self.update_widgets_status()
        
    def stop_recording(self):
        ret = self.camera.stop_record()
        if not ret:
            QMessageBox.information(self, "Error", "No Recording yet.")
            return
        self.update_widgets_status()

#----------------PLC Handle Methods-----------------------------------

    def connect_plc(self):
        ip = self.lineEdit_ip_plc.text().strip()
        if not ip:
            QMessageBox.warning(self,"Error","Missing IP address")
            return
        self.plc.ip = ip
        try:
            rack = int(self.lineEdit_rack.text().strip())
            slot = int(self.lineEdit_slot.text().strip())
        except ValueError:
            QMessageBox.warning(self, "Error", "Rack/Slot must be integers")
            return
        self.plc.rack = rack
        self.plc.slot = slot
        ret = self.plc.connect()
        if ret:
            QMessageBox.information(self,"Message",f"Connected IP: {self.plc.ip}")
            self.update_widgets_status()
        else:
            QMessageBox.warning(self,"Error","Can't connect to PLC ")
            self.update_widgets_status()

    def disconnect_plc(self):
        ret = self.plc.disconnect()
        if ret:
            QMessageBox.information(self,"Message","Disconnected")
            self.update_widgets_status()
        else:
            QMessageBox.information(self,"Message","Can't Disconnect")
            self.update_widgets_status()

#----------------Conveyor Handle Methods--------------------------------------

    def _conveyor_handle(self, db_address_line_edit, status_label, action_name: str):
        
        db_address = db_address_line_edit.text().strip()
        if not self.plc.connected:
            print("[Conveyor] Error: PLC was not connected.")
            self.pushButton_start_conveyor.setEnabled(True)
            self.pushButton_stop_conveyor.setEnabled(False)
            return
        ret = self.plc.set_bool_norm(db_address)
        if not ret:
            QMessageBox.warning(self, "Warning", "Invalid address or communication error.")
            self.label_status_conveyor.setText("Error")
            self.pushButton_start_conveyor.setEnabled(True)
            self.pushButton_stop_conveyor.setEnabled(False)
        else:
            status_label.setText("ON" if action_name == "Start" else "OFF")
            print(f"[Conveyor] Success! Sended signal {action_name} to conveyor.")
            if action_name == "Start":
                self.pushButton_start_conveyor.setEnabled(False)
                self.pushButton_stop_conveyor.setEnabled(True)
                self.label_status_conveyor.setText("ON")
            else:
                self.pushButton_start_conveyor.setEnabled(True)
                self.pushButton_stop_conveyor.setEnabled(False)
                self.label_status_conveyor.setText("OFF")

    def start_conveyor(self):
        self._conveyor_handle(self.lineEdit_DB_start_conveyor, self.label_status_conveyor, "Start")

    def stop_conveyor(self):
        self._conveyor_handle(self.lineEdit_DB_stop_conveyor, self.label_status_conveyor, "Stop")

#----------------Classify Handle Methods-----------------------------------------------

    def _prepare_classification(self) -> bool:
        if self.classify.model is None:
            QMessageBox.warning(self, "Error", "No model Loaded. Please Click Setting.")
            return False
        return True

    def start_classify_auto(self):
        if not self._prepare_classification():
            return
        if self.classify.reset_time is not None:
            self.last_reset_time = time.time()

            if self.reset_timer.isActive():
                self.reset_timer.stop()
            self.reset_timer.start(1000)

        self.start_classify_worker()
        self.classify.classify_flag = True
        self.update_widgets_status()
        print("Started to classify automatically.")


    def stop_classify_auto(self):
        if self.reset_timer.isActive():
            self.reset_timer.stop()

        self.stop_classify_worker()
        self.classify.classify_flag = False
        self.update_widgets_status()
        print("Classification stopped.")

        # re-initialize display
        self.label_crop.setPixmap(QPixmap(1,1))
        self.label_type.setText(f"N/A")
        self.label_send_toDB.setText("N/A")

    # QThread Methods for classify task 

    def start_classify_worker(self):
        if self.classify_worker and self.classify_worker.isRunning():
            self.classify_worker.stop()
            self.classify_worker.wait()

        self.classify_worker = Box.ClassifyWorker(self.classify)
        self.classify_worker.frame_ready.connect(self.handle_classify_worker_result)
        self.classify_worker.start()

    def stop_classify_worker(self):
        if self.classify_worker and self.classify_worker.isRunning():
            self.classify_worker.stop()
            self.classify_worker.wait()
            self.classify_worker = None
    
    def handle_classify_worker_result(self, annotated_frame, cls_id, crop_roi):
        if cls_id is not None:
                if self.plc.connected:
                    self.send_signal_toPlc(cls_id)
                else:
                    print("[Classification] PLC was not connected. Not able to send signal to PLC.")

        if crop_roi is not None:
            w = self.label_crop.width()
            h = self.label_crop.height()
            if w > 0 and h > 0:
                pixmap_roi = self.camera.to_qpixmap(crop_roi)
                if not pixmap_roi.isNull():
                    scaled = pixmap_roi.scaled(w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                    self.display_results(cls_id, scaled)

        w = self.frame.width()
        h = self.frame.height()
        if w > 0 and h > 0:
            frame_qpixmap = self.camera.to_qpixmap(annotated_frame)
            if not frame_qpixmap.isNull():
                scaled = frame_qpixmap.scaled(w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.frame.setPixmap(scaled)

        if self.camera.capture_flag:
            ret = self.camera.capture(annotated_frame)
            if not ret:
                QMessageBox.warning(self, "Error", "Camera not enabled or unable to read frame.")
                
            self.camera.capture_flag = False

        if self.camera.recording_flag:
            if self.camera.out is not None:
                self.camera.out.write(annotated_frame)
            else:
                print("[Recording] Warning: Recording Object was not created.")
    
    def send_signal_toPlc(self, id: int) -> bool:
        if not hasattr(self, 'plc') or not hasattr(self.plc, 'set_bool_norm'):
            print("Error: PLC is missing or does not support 'set_bool_norm'.")
            return False

        entry = self.classify.class_id_color_map.get(id)
        addr = entry[0] if entry else self.classify.default_plc_address

        if not self.plc.set_bool_norm(addr):
            print(f"Error: Unable to send signal to {addr}.")
            return False

        print(f"[Classification] Class Id {id} - Sent successfully to DB{addr}.")
        return True
    
    def set_class_ids_to_classify(self, data):
        self.classify.class_id_color_map.clear()
        if data is not None:
            self.classify.class_id_color_map = data
    
    def check_and_reset_safely(self):
        now = time.time()
        reset_circle_flag = False
        reset_tracker_flag = False
        if now - self.last_reset_time >= self.classify.reset_time[2]:
            print(f"[Auto] Clear Counted Track ID Set every: {self.classify.reset_time[0]} {self.classify.reset_time[1]}. Conveyor and Classify Task will be stopped and restarted.")
            reset_circle_flag = True

        if self.classify.max_seen_track_id >= self.classify.max_track_id_limit:
            print(f"[Tracker] Track ID overflow {self.classify.max_track_id_limit} — Resetting tracker...")
            reset_tracker_flag = True

        if reset_circle_flag or reset_tracker_flag:
            try:
                self.stop_conveyor()
            except:
                print("Can't send Stop conveyor Signal.")
                pass

            self.stop_classify_auto()
            if reset_circle_flag:
                self.classify.counted_track_ids.clear()
            if reset_tracker_flag:
                self.classify.reset_tracker()
            
            self.last_reset_time = now
            print("Restarting....in 3s")
            self.start_classify_auto()
            try:
                self.start_conveyor()
            except:
                print("Can't send Start conveyor Signal")
                pass

#----------------DIsplay Handle Methods--------------------

    def setup_logging(self):
        sys.stdout = Box.Log(self.plainTextEdit_log, max_blocks=100, terminal=False, parent=self)
        sys.stderr = Box.Log(self.plainTextEdit_log, max_blocks=100, terminal=False, parent=self)

    def display_results(self, id: int, crop: QPixmap):
        self.label_crop.setPixmap(crop)

        name = self.classify.model.names.get(id, "Undefined")
        self.label_type.setText(f"[{name}] ID:{id}")

        addr = self.classify.class_id_color_map.get(id, (None,))[0]
        self.label_send_toDB.setText(f"DB{addr}" if addr else "N/A")
    
    def update_frame(self):
        
        frame = self.camera.read_frame()

        if frame is None:
            if self.classify.test_flag and self.camera._running:
                QMessageBox.information(self, "Test Mode", "Test Video ended.")

                self.classify.test_flag = False
                self.timer.stop()
                self.stop_camera()
            return
        else:
            if self.classify.classify_flag and self.classify_worker:
                self.classify_worker.read_frame(frame)
            else:
                w = self.frame.width()
                h = self.frame.height()
                if w > 0 and h > 0:
                    frame_qpixmap = self.camera.to_qpixmap(frame)
                    if not frame_qpixmap.isNull():
                        scaled = frame_qpixmap.scaled(w, h, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                        self.frame.setPixmap(scaled)
                    
                if self.camera.auto_capture:
                    ret = self.camera.capture(frame)
                    if ret:
                        print("[AutoCap] Captured image successfully.")
                    else:
                        print("[AutoCap] Capture failed.")
                    self.camera.auto_capture = False

                if self.camera.capture_flag:
                    ret = self.camera.capture(frame)
                    if not ret:
                        QMessageBox.warning(self, "Error", "Camera not enabled or unable to read frame.")
                        
                    self.camera.capture_flag = False

                if self.camera.recording_flag:
                    if self.camera.out is not None:
                        self.camera.out.write(frame)
                    else:
                        print("[Recording] Warning: Recording Object was not created.")

    def update_widgets_status(self):
        if self.camera.cap is None:
            self.pushButton_stop_camera.setEnabled(False)
        else:
            self.pushButton_stop_camera.setEnabled(True)

        if len(self.camera.available_camera_id) > 1:
            self.pushButton_change_camera.setEnabled(True)
        else:
            self.pushButton_change_camera.setEnabled(False)
        
        if not self.camera.recording_flag:
            self.pushButton_start_record.setEnabled(True)
            self.pushButton_stop_record.setEnabled(False)
        else:
            self.pushButton_start_record.setEnabled(False)
            self.pushButton_stop_record.setEnabled(True)
        if self.auto_cap_timer.isActive():
            self.pushButton_auto_cap.setEnabled(False)
            self.pushButton_stop_autocap.setEnabled(True)
        else:
            self.pushButton_auto_cap.setEnabled(True)
            self.pushButton_stop_autocap.setEnabled(False)

        if not self.plc.connected:
            self.pushButton_connect_plc.setEnabled(True)
            self.pushButton_disconnect_plc.setEnabled(False)
            self.label_status_plc.setText("Disconnected")
        else:
            self.pushButton_connect_plc.setEnabled(False)
            self.pushButton_disconnect_plc.setEnabled(True)
            self.label_status_plc.setText("Connected")

        if not self.classify.test_flag:
            self.pushButton_test_mode.setEnabled(True)
            self.pushButton_stop_test.setEnabled(False)
        else:
            self.pushButton_test_mode.setEnabled(False)
            self.pushButton_stop_test.setEnabled(True)
        if not self.classify.classify_flag:
            self.pushButton_start_classify.setEnabled(True)
            self.pushButton_stop_classify.setEnabled(False)
            self.label_status_classify.setText("OFF")
        else:
            self.pushButton_start_classify.setEnabled(False)
            self.pushButton_stop_classify.setEnabled(True)
            self.label_status_classify.setText("ON")
        
#--------------------Dialog Window Methods-------------------------------------

    def open_setting_window(self):
        try:
            self.setting_window = ClassifyDialog(self)
            self.setting_window.show()
        except Exception as e:
            print("Error when open setting window:", e)

#---------------------Test mode methods--------------------------------------

    def select_video_path(self):
        file_path,_ = QFileDialog.getOpenFileName(self, "Select Video", "", "Video files (*.mp4 *.avi);;All files (*)")
        if file_path:
            self.lineEdit_test_link.setText(file_path)

    def test_mode(self):
        test_video_path = self.lineEdit_test_link.text().strip()
        
        if not test_video_path:
             QMessageBox.warning(self, "Error", "No test video link selected.")
             return
    
        ret = self.camera.open_source(test_video_path)
        if not ret:
            QMessageBox.warning(self, "Error", "Can't open test video.")
            self.camera.close()
            return
       
        if self.timer.isActive():
                self.timer.stop()
        if self.camera.fps > 0:
            time_interval_ms = 1000 / self.camera.fps
            self.timer.start(time_interval_ms)
        else:
            self.timer.start(30)

        self.classify.test_flag = True
        self.update_widgets_status()

        print("[Test Mode] Starting test mode from video.")

    def stop_test(self):
        if self.timer.isActive():
                self.timer.stop()
        print("[Test Mode] Test stopped.")
        self.classify.test_flag = False
        self.stop_camera()
        
    
#-------------------------------exit mothod-------------------------------------- 
    def closeEvent(self, event):
        if self.timer and self.timer.isActive():
            self.timer.stop()
        if self.reset_timer and self.reset_timer.isActive():
            self.reset_timer.stop()
        if self.auto_cap_timer and self.auto_cap_timer.isActive():
            self.auto_cap_timer.stop()
        if self.camera_worker and self.camera_worker.isRunning():
            self.camera_worker.stop()
            self.camera_worker.wait()
        if self.classify_worker and self.classify_worker.isRunning():
            self.classify_worker.stop()
            self.classify_worker.wait()
        if self.camera:
            self.camera.close()
        if self.plc:
            self.plc.disconnect()
        self.classify.reset()
        event.accept()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CameraApp()
    window.show()
    sys.exit(app.exec())
