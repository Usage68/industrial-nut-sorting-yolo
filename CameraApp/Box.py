import cv2
import os
import numpy as np
import time
import sys
from PySide6.QtGui import QImage, QPixmap
from PySide6.QtCore import QThread, QObject, Signal
from snap7.client import Client
from snap7.util import set_bool
from snap7.type import Areas
from PySide6.QtGui import QTextCursor
from ultralytics import YOLO
import torch


class Camera:
    def __init__(self, resolution=(640, 480)):
        self.resolution = resolution
        self.cap = None
        self.fps = 30.0
        self.index = 0
        self.available_camera_id = []
        self.save_path = ""
        self.out = None
        self.capture_flag = False
        self.auto_capture = False
        self.recording_flag = False
        self._is_video_source = False 
        self._running = False
    
    def get_fps(self):
        self.fps = self.cap.get(cv2.CAP_PROP_FPS)
        if self.fps <= 0 or self.fps > 30:
            self.fps = 25
            print(f"[Camera] Warning: fallback to FPS = {self.fps}")
        else:
            print(f"[Camera] FPS: {self.fps}")
        return self.fps
    
    def _is_ready(self) -> bool:
        return self.cap is not None and self.cap.isOpened()

    def start(self, source_id: int = None) -> bool:
        if self._is_ready():
            self.close()
        if source_id is not None:
            self.index = source_id

        self.cap = cv2.VideoCapture(self.index)
        self.get_fps()
        self._is_video_source = False
        self.set_resolution()
        time.sleep(0.2)

        if not self._is_ready():
            print(f"[Camera] Can't Open Camera ID {self.index}.")
            self.cap = None
            return False
        
        self._running = True
        print(f"[Camera] Camera {self.index} started with resolution {self.resolution[0]}x{self.resolution[1]}.")
        return True

    def open_source(self, source_path: str) -> bool:
        if self._is_ready():
            self.close()
        self.cap = cv2.VideoCapture(source_path)
        self.get_fps()
        self._is_video_source = True

        if not self._is_ready():
            print(f"[Camera] Error: Can't open video: {source_path}.")
            self.cap = None
            return False

        self._running = True

        print(f"[Camera] Video Opened: {source_path}.")
        return True

    def set_resolution(self):
        if self._is_ready():
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.resolution[0])
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.resolution[1])
            actual_width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            actual_height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            print(f"[Camera] Requested: {self.resolution[0]}x{self.resolution[1]} → Actual: {actual_width}x{actual_height}")
            self.resolution = (actual_width, actual_height)
        else:
            print("[Camera] Warning: Camera is not available.")

    def available_camera_check(self, max_test: int = 5):
        self.available_camera_id.clear()
        print("[Camera] Check for available camera...")
        for i in range(max_test):
            cap = cv2.VideoCapture(i)
            if cap.isOpened():
                self.available_camera_id.append(i)
                print(f"[Camera] Found camera ID: {i}")
            
            cap.release()
        if not self.available_camera_id:
            print("[Camera] No Camera found.\n")
            self.index = -1
        else:
            self.index = self.available_camera_id[0]
            print(f"[Camera] Total available cameras: {len(self.available_camera_id)}\n")

    def next(self) -> bool:
        if not self.available_camera_id:
            print("[Camera] No Camera found.\n")
            return False
        if self.index not in self.available_camera_id: 
            self.index = self.available_camera_id[0]
        else:
            current_pos = self.available_camera_id.index(self.index)
            next_pos = (current_pos + 1) % len(self.available_camera_id)
            self.index = self.available_camera_id[next_pos]
        return True

    def read_frame(self):
        if self._is_ready():
            ret, frame = self.cap.read()
            if ret:
                return frame
        return None
        
    def to_qpixmap(self, image) -> QPixmap:
        if image is None:
            return QPixmap(1,1)
        
        rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        bytes_per_line = ch * w
        qt_image = QImage(rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)

        return QPixmap.fromImage(qt_image)

    def capture(self, frame) -> bool:
        if not self._is_ready() or not self._running:
            print("[Camera] Camera/video not enabled.")
            return False
        if not self.save_path or not os.path.isdir(self.save_path):
                print("[Camera] No Save folder selected.")
                return False
        if frame is None:
            print("[Camera] Error: No frame.")
            return False
            
        filename = time.strftime("%Y%m%d_%H%M%S") + ".jpg"
        path = os.path.join(self.save_path, filename)
        try:
            cv2.imwrite(path, frame)
            print(f"[Camera] Image Saved to: {path}")
            return True
        except Exception as e:
            print(f"[Camera] Error: {e}")
            return False

    def record(self) -> bool:
        if not self._is_ready() or not self._running:
            print("[Camera] Camera/video not enabled.")
            return False
        if self.recording_flag:
            print("[Camera] Already recording..")
            return True
        if not self.save_path or not os.path.isdir(self.save_path):
            print("[Camera] No Save folder selected.")
            return False
        filename = time.strftime("%Y%m%d_%H%M%S") + ".avi"
        path = os.path.join(self.save_path, filename)
        width = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        fps = self.get_fps()
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        try:
            self.out = cv2.VideoWriter(path, fourcc, fps, (width, height))
            if not self.out.isOpened():
                print(f"[Camera]❌ Error: Can't not create video object:{path}")
                self.out = None
                return False
            self.recording_flag = True
            print(f"[Camera] Start recording to: {path}")
            return True
        except Exception as e:
            print(f"[Camera] Error: {e}")
            return False

    def stop_record(self):
        if self.recording_flag:
            self.recording_flag = False
            if self.out:
                self.out.release()
                self.out = None
                print(f"[Camera] Record Stopped. Video Saved to {self.save_path}.")
            return True
        else:
            print("[Camera] No recording yet.")
            return False


    def close(self):
        if self._running:
            self._running = False
        if self.cap:
            self.cap.release()
            self.cap = None
        if self.out:
            self.out.release()
            self.out = None
        self.save_path = "" 
        self.capture_flag = False
        self.auto_capture = False
        self.recording_flag = False
        self._is_video_source = False 
        print("[Camera] Resources released.")

class Classify:
    def __init__(self):
        self.model_path = ""
        self.model = None
        self.device = 'cpu'

        self.counted_track_ids = set()
        self.max_seen_track_id = 0
        self.max_track_id_limit = 1000

        self.default_plc_address = "1.0.3"

        self.class_id_color_map = {}
        self.default_bbox_color = (255, 255, 0)
        self.reset_time = None
        self.classify_flag = False
        self.test_flag = False

    def load_model(self, model_path: str) -> bool:
        if not model_path:
            print("[Classification] Error:No model path selected.")
            return False
        if not os.path.exists(model_path):
            print(f"[Classification] Error:❌ Not Found model: {model_path}")
            return False
        try:
            self.model = YOLO(model_path)
            _ = self.model.names
            print(f"[Classification] Model Loaded successfully from: {model_path}")

            self.model_path = model_path

            if torch.cuda.is_available():
                self.device = 0
                print(f"[Classification] GPU detected. Using GPU:{torch.cuda.get_device_name(0)} for inference.")
            else:
                self.device = 'cpu'
                print("[Classification] GPU not available, using CPU for inference.")
            return True
        except Exception as e:
            print(f"[Classification]❌ Failed to load model: {e}")
            self.model = None
            return False

    def track(self, image) -> tuple:
        if self.model is None:
            print("[Classification] Warning: No model selected.")
            return image, None, None
        if image is None:
            print("[Classification] Warning: Input frame is None.")
            return None, None, None
        
        h,w = image.shape[:2]
        cy = h//2
        org_img = image.copy()
        results = self.model.track(image, persist=True, tracker = 'bytetrack.yaml',device = self.device, verbose = False)
        boxes = results[0].boxes if results and results[0].boxes else None
        masks = results[0].masks if results and results[0].masks else None
        if masks is not None:
            masks_data = masks.data.cpu().numpy() 
        else:
            masks_data = None

        if boxes is None or len(boxes) == 0:
            cv2.line(image, (0, cy), (w, cy), (0, 255, 255), 2)
            return image, None, None

        cls_id_return = None
        crop_roi = None

        for i, box in enumerate(boxes):
            mask = masks_data[i] if masks_data is not None else None
            if box.id is None:
                continue

            obj_id = int(box.id.item()) 
            if obj_id > self.max_seen_track_id:
                self.max_seen_track_id = obj_id

            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            center_y = (y1+y2)//2
            cls_id = int(box.cls[0].item())

            if obj_id not in self.counted_track_ids and abs(cy - center_y) < 20:
                self.counted_track_ids.add(obj_id)
                crop_roi = org_img[y1:y2, x1:x2]
                cls_id_return = cls_id
            

            if obj_id in self.counted_track_ids:
                class_info = self.class_id_color_map.get(cls_id) if self.class_id_color_map else None
                color = class_info[1] if class_info else self.default_bbox_color
            else:
                color = (255, 255, 255)
    
            if mask is not None:
                color_mask = np.zeros_like(image, dtype=np.uint8)
                color_mask[mask > 0.5] = color
                alpha = 0.4
                image = cv2.addWeighted(color_mask, alpha, image, 1 - alpha, 0)
                
            cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)
            cv2.putText(image, f"[ID:{cls_id}]{self.model.names.get(cls_id,'Undefined')}", (x1, y1-35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            cv2.putText(image, f"TrackID:{obj_id}", (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

        cv2.line(image, (0, cy), (w, cy), (0, 255, 255), 1)
        return image, cls_id_return, crop_roi

    def reset_tracker(self):
        if self.model:
            self.model = YOLO(self.model_path)
            self.max_seen_track_id = 0
            self.counted_track_ids.clear()
            print("[Classification]Tracker has been reset.")
    
    def reset(self):
        self.model = None
        self.model_path = ""
        self.counted_track_ids.clear()
        self.max_seen_track_id = 0
        self.classify_flag = False
        self.test_flag = False
        print("[Classification] Model reset successfully.")


class Log(QObject):
    log_signal = Signal(str)

    def __init__(self, widget, max_blocks = 100, terminal = False, parent = None):
        super().__init__(parent)
        self.widget = widget
        self.max_blocks = max_blocks
        self.terminal = terminal
        self.original_stdout = sys.__stdout__ if terminal else None
        self.original_stderr = sys.__stderr__ if terminal else None

        self.log_signal.connect(self._append_text)
    def write(self, text):
        if text.strip() == "":
            return
        self.log_signal.emit(text.strip())

        if self.terminal and self.original_stdout:
            self.original_stdout.write(text)
            self.original_stdout.flush()
        if self.original_stderr and sys.stderr is self and self.original_stderr != sys.__stderr__:
            self.original_stderr.write(text)
            self.original_stderr.flush()

    def flush(self):
        if self.terminal:
            if self.original_stdout:
                self.original_stdout.flush()
            if self.original_stderr and sys.stderr is self and self.original_stderr != sys.__stderr__:
                self.original_stderr.flush()

    def _append_text(self, text):
        self.widget.appendPlainText(text)
        if self.widget.blockCount() > self.max_blocks:
            cursor = self.widget.textCursor()
            cursor.movePosition(QTextCursor.Start)
            cursor.select(QTextCursor.BlockUnderCursor)
            cursor.removeSelectedText()
            cursor.deleteChar()


class Plc:
    def __init__(self, ip: str = '', rack: int = 0, slot: int = 1):
        self.client = Client()
        self.connected = False
        self.ip = ip
        self.rack = rack
        self.slot = slot

    def connect(self) -> bool:
        if self.connected:
            print("[PLC] Warning: Connected yet.")
            return True
        try:
            self.client.connect(self.ip, self.rack, self.slot)
            if self.client.get_connected():
                self.connected = True
                print(f"[PLC] Connected to PLC at {self.ip}:{self.rack}/{self.slot}.")
                return True
            else:
                self.connected = False
                print(f"[PLC] Can't Connect to PLC at {self.ip}:{self.rack}/{self.slot}.")
                return False
        except Exception as e:
            import traceback
            print(f"[PLC] Error: {e}")
            traceback.print_exc()
            return False
    def disconnect(self) -> bool:
        if not self.connected:
            print("[PLC] Warning: Not connected yet.")
            return True
        try:
            self.client.disconnect()
            self.connected = False
            print("[PLC] Disconnected.")
            return True
        except Exception as e:
            import traceback
            print(f"[PLC] Error: {e}")
            traceback.print_exc()
            return False
        
    def set_bool(self, db_number: int, byte_index: int, bit_index: int, value: bool) -> bool:
        if not self.connected:
            print("[PLC] Not Connected yet.")
            return False
        try:
            data = self.client.read_area(Areas.DB, db_number, byte_index, 1)
            set_bool(data, 0, bit_index, value)
            self.client.write_area(Areas.DB, db_number, byte_index, data)
            print(f"[PLC] Writing to DB{db_number}.{byte_index}.{bit_index} = {value}")
            return True
        except Exception as e:
            import traceback
            print(f"[PLC] Error: {e}")
            traceback.print_exc()
            return False
        
    def convert_address(self, address: str) -> tuple[int, int, int] | None:   # "a.b.c" -> a, b, c
        if not address or address == "":
            print("[PLC] Error: Address empty.")
            return None
        try:
            parts = address.strip().split(".")
            if len(parts) != 3:
                print(f"[PLC] Error: Invalid address format '{address}'. Requires format 'DB.Byte.Bit'.")
                return None
            db_number, byte_index, bit_index = map(int, parts)
            if db_number < 1 or byte_index < 0 or not (0 <= bit_index <= 7):
                print(f"[PLC] Error: Invalid address values '{address}'. DB >= 1, Byte >= 0, Bit (0-7).")
                return None
    
            return db_number, byte_index, bit_index
        except ValueError as e:
            print(f"[PLC] Error: Address '{address}' contains non-numeric values: {e}")
            return None
    
    def set_bool_norm(self, address: str, value: bool = True) -> bool:
        result = self.convert_address(address)
        if result is not None:
            db_number, byte_index, bit_index = result
            ret = self.set_bool(db_number, byte_index, bit_index, value)
            if not ret:
                print(f"[PLC] Unable to set bit at DB{db_number}.{byte_index}.{bit_index}")
            return ret
        else:
            print(f"[PLC] Invalid address '{address}'.")
            return False

class ClassifyWorker(QThread):
    frame_ready = Signal(object, object, object)
    def __init__(self,classify):
        super().__init__()
        self.classify = classify
        self.running = False
        self.frame = None

    def run(self):
        self.running = True
        while self.running:
            if self.frame is not None:
                frame, cls_id, crop_roi = self.classify.track(self.frame)

                self.frame_ready.emit(frame, cls_id, crop_roi)
                self.frame = None
            else:
                time.sleep(0.005)  # Avoid CPU 100%
    def read_frame(self, frame):
        self.frame = frame

    def stop(self):
        self.running = False

class CameraWorker(QThread):
    finished = Signal(bool)
    def __init__(self, camera):
        super().__init__()
        self.camera = camera
        self.running = False

    def run(self):
        self.running = True
        try:
            ret = self.camera.start()
        except Exception as e:
            print(f"[CameraWorker] Exception: {e}")
            ret = False
        
        self.running = False
        self.finished.emit(ret)
    
    def stop(self):
        print("[CameraWorker] stop() called")
        self.running = False
