from PySide6.QtWidgets import (
    QHeaderView, QTableWidgetItem,
    QMessageBox, QFileDialog, QDialog
)
from PySide6.QtCore import Qt, QSettings
from Setting_window_ui import Ui_Dialog
import ast


class ClassifyDialog(QDialog, Ui_Dialog):
    def __init__(self, parent = None):
        super().__init__(parent)
        self.setupUi(self)

        self._load_model = None
        self._save_data = False
        self._color_bgr_map = {
            # Basic Colors
            "red":       (0, 0, 255),
            "green":     (0, 255, 0),
            "blue":      (255, 0, 0),
            "white":     (255, 255, 255),
            "black":     (0, 0, 0),
            "gray":      (128, 128, 128),

            # Bright Colors
            "yellow":    (0, 255, 255),
            "cyan":      (255, 255, 0),
            "magenta":   (255, 0, 255),
            "orange":    (0, 165, 255),
            "pink":      (203, 192, 255),
            "lime":      (0, 255, 128),
            "aqua":      (255, 255, 128),

            # Deep/Soft Tones
            "purple":    (128, 0, 128),
            "navy":      (128, 0, 0),
            "teal":      (128, 128, 0),
            "maroon":    (0, 0, 128),
            "olive":     (0, 128, 128),
            "brown":     (42, 42, 165),
            "gold":      (0, 215, 255),
            "silver":    (192, 192, 192),

            # Personal/Custom
            "jack97":    (98, 174, 204),
            "lavender":  (230, 230, 250),
            "mint":      (170, 255, 195),
            "salmon":    (114, 128, 250),
            "sky":       (235, 206, 135),
            "default":   (0, 255, 255) 
        }
        
        self.setWindowTitle("Setting")
        self.setup_data()
        # Alignment
        header = self.tableWidget_id_db.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)


        # TableWidget Class ID & DB address handle events
        self.pushButton_add_row.clicked.connect(self.add_row)
        self.pushButton_remove_row.clicked.connect(self.remove_row)
        self.pushButton_save_setting.clicked.connect(self.on_save_clicked)

        #M Model handle events
        self.button_select_model.clicked.connect(self.select_model_path)
        self.pushButton_load.clicked.connect(self.load_model)
        self.pushButton_reset.clicked.connect(self.reset_model)



    def setup_data(self):
        parent = self.parent()
        if not parent or not hasattr(parent, 'classify'):
            QMessageBox.critical(self, "Error", "classify() not found in parent.")

        if parent.classify.model is not None:
            self._load_model = True
            self.lineEdit_model_link.setText(parent.classify.model_path)
        else:
            self._load_model = False

        if parent.classify.class_id_color_map:
            self.load_dict_to_table(self.tableWidget_id_db, parent.classify.class_id_color_map)

        if parent.classify.max_track_id_limit:
            self.lineEdit_max_track_id.setText(str(parent.classify.max_track_id_limit))
        else:
            self.lineEdit_max_track_id.setText("3000")
        
        if parent.classify.default_plc_address:
            self.lineEdit_default_addess.setText(parent.classify.default_plc_address)
        else:
            self.lineEdit_default_addess.setText("1.0.3")    
        
        if parent.classify.default_bbox_color:
            b, g, r = parent.classify.default_bbox_color
            color_text = f"({r}, {g}, {b})"
            self.lineEdit_default_color.setText(color_text)
        settings = QSettings("J97Entertainment", "JackApp")
        index = settings.value("Selected_combo_index", 0, int)
        self.comboBox_system_reset_time.setCurrentIndex(index)



    def load_dict_to_table(self,table, data: dict[int, tuple[str, tuple[int, int, int]]]):
        """
        Hiển thị dữ liệu từ dict lên QTableWidget.

        Args:
            table: QTableWidget
            data: dict có dạng {id: (addr, color_bgr)}
        """
        table.setRowCount(0) 

        for row, (class_id, (addr, color_bgr)) in enumerate(data.items()):

            table.insertRow(row)

            item_id = QTableWidgetItem(str(class_id))
            item_id.setTextAlignment(Qt.AlignCenter)
            table.setItem(row, 0, item_id)

            item_addr = QTableWidgetItem(addr)
            item_addr.setTextAlignment(Qt.AlignCenter)
            table.setItem(row, 1, item_addr)

            color_text = f"({color_bgr[2]}, {color_bgr[1]}, {color_bgr[0]})"
            item_color = QTableWidgetItem(color_text)
            item_color.setTextAlignment(Qt.AlignCenter)
            table.setItem(row, 2, item_color)

    def add_row(self, class_id = "", plc_address = "", color = ""):
        row = self.tableWidget_id_db.rowCount()
        self.tableWidget_id_db.insertRow(row)

        item_id = QTableWidgetItem(str(class_id))
        item_id.setTextAlignment(Qt.AlignCenter) 
        self.tableWidget_id_db.setItem(row, 0, item_id) 

        item_addr = QTableWidgetItem(str(plc_address))
        item_addr.setTextAlignment(Qt.AlignCenter) 
        self.tableWidget_id_db.setItem(row, 1, item_addr)

        item_color = QTableWidgetItem(str(color))
        item_color.setTextAlignment(Qt.AlignCenter) 
        self.tableWidget_id_db.setItem(row, 2, item_color)
    
    def remove_row(self):
        selected = self.tableWidget_id_db.currentRow()
        if selected >= 0:
            self.tableWidget_id_db.removeRow(selected)
        else:
            QMessageBox.information(self, "Information", "Please select a row to delete.")



    def select_model_path(self):
        file_path,_ = QFileDialog.getOpenFileName(self, "Select Model", "", "Model files (*.pt *.onnx *.engine);;All files (*)")
        if file_path:
            self.lineEdit_model_link.setText(file_path)

    def load_model(self):
        model_path = self.lineEdit_model_link.text().strip()
        if not model_path:
            QMessageBox.warning(self, "Error", "No Model link selected.")
            return False
        
        parent = self.parent()
        if not parent or not hasattr(parent, 'classify'):
            QMessageBox.critical(self, "Error", "Classifier component not found in main window.")
            return False
        success = parent.classify.load_model(model_path)
        if not success:
            QMessageBox.warning(self, "Error", "Failed to Load Model. Check model path or model format.")
            return False
        QMessageBox.information(self, "Success", "Model Loaded successfully.")
        self._load_model = True
        return True
    
    def extract_bgr_from_table_item(self, color_str: str) -> tuple[int, int, int] | None:
        
        try:
            rgb = ast.literal_eval(color_str) 
            if isinstance(rgb, tuple) and len(rgb) == 3:
                r, g, b = rgb
                if all(isinstance(x, int) and 0 <= x <= 255 for x in (r, g, b)):
                    return (b, g, r)
        except Exception as e:
            print(f"Color parsing error: {e}. Set default color for classified Class ID as Yellow")

        return None
    
    def reset_model(self) -> bool:
        parent = self.parent()
        if not parent or not hasattr(parent, 'classify'):
            QMessageBox.critical(self, "Error", "Classifier component not found in main window.")
            return False
        try:
            parent.classify.reset()
            QMessageBox.information(self, "Reset Successful", "The model has been reset.")
            self._load_model = False
            return True
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to reset model:\n{str(e)}")
            return False


    def read_table_to_dict(self) -> dict[int, tuple[str, tuple[int, int, int]]] | None:
        table = self.tableWidget_id_db
        row_count = table.rowCount()

        if row_count == 0:
            QMessageBox.warning(self, "Empty Table", "No class ID or PLC address provided.")
            return None

        class_id_color_map = {} 

        for row in range(row_count):
            item_id = table.item(row, 0)
            item_addr = table.item(row, 1)
            item_color = table.item(row, 2)

            if item_id is None or item_addr is None or item_color is None:
                QMessageBox.warning(self, "Empty Cell", f"Row {row + 1} has empty cells.")
                return None

            id_text = item_id.text().strip()
            addr_text = item_addr.text().strip()
            color_text = item_color.text().strip().lower()


            if not id_text:
                QMessageBox.warning(self, "Empty Data", f"Class ID Row {row + 1} is missing data.")
                return None
            
            
            if color_text:
                color = (
                    self._color_bgr_map.get(color_text)
                    or self.extract_bgr_from_table_item(color_text)
                )
                if color is None:
                    color = self.get_default_color()

            if not id_text.isdigit():
                QMessageBox.warning(self, "Invalid ID", f"Row {row + 1} has invalid Class ID (not an integer).")
                return None

            class_id = int(id_text)

            if class_id in class_id_color_map:
                continue


            parent = self.parent()
            if not parent or not hasattr(parent, 'plc'):
                QMessageBox.critical(self, "Error", "Cannot validate PLC address: plc() not found in parent.")
                return None
            
            if addr_text:
                plc_result = parent.plc.convert_address(addr_text)
                if plc_result is None:
                    QMessageBox.warning(self, "Invalid PLC Address", f"Row {row + 1} has invalid PLC address '{addr_text}'.")
                    return None
            else:
                addr_text = self.get_default_address()

            class_id_color_map[class_id] = (addr_text, color)
    

        return class_id_color_map if class_id_color_map else None
    
    def get_default_color(self) -> tuple[int, int, int]:
        color = None
        if self.lineEdit_default_color:
            color_text = self.lineEdit_default_color.text().strip()
            if color_text:
                color = (
                            self._color_bgr_map.get(color_text)
                            or self.extract_bgr_from_table_item(color_text)
                        )
        if color is None:
            color = self._color_bgr_map.get("default")
            if color is None:
                color = (0, 255, 255)
            print("Not able to get color. Select Default as Yellow.")

        return color
    
    def get_default_address(self) -> str:
        addr = ""

        if self.lineEdit_default_addess: 
            addr = self.lineEdit_default_addess.text().strip()
            if addr:
                parent = self.parent()
                if parent and hasattr(parent, 'plc'):
                    plc_result = parent.plc.convert_address(addr)
                    if plc_result is None:
                        print(f"Invalid PLC address '{addr}'. Expected format: 'x.y.z'.")
                        addr = ""
                else:
                    print("Parent or PLC not available. Skipping address validation.")
                    addr = ""

        if not addr:
            addr = "1.0.3"
            print("Not able to read Default Address. Fallback to '1.0.3'.")

        return addr

    def get_default_max_track_id(self) -> int:
        max_track_id = None

        if self.lineEdit_max_track_id:
            text = self.lineEdit_max_track_id.text().strip()
            if text.isdigit():
                value = int(text)
                if value > 0:
                    max_track_id = value
                else:
                    print(f"Invalid value '{value}'. Must be greater than 0.")
            else:
                print(f"Invalid input '{text}'. Expected a positive integer.")

        if max_track_id is None:
            print("Not able to read Max Tracking ID. Fallback to 3000.")
            max_track_id = 3000

        return max_track_id
    
    def parse_time_duration(self, text: str) -> tuple[int, int, int] | None:
        """
        Phân tích chuỗi thời gian (vd: '1 minute') thành:
        - số lượng (int)
        - đơn vị (str)
        - tổng số giây (int)

        Trả về tuple (number, unit, total_seconds) hoặc None nếu lỗi.
        """
        text = text.strip()
        parts = text.split(maxsplit=1)
        if len(parts) != 2:
            return None

        try:
            number = int(parts[0])
            unit = parts[1].strip().lower()
        except ValueError:
            return None

        match unit:
            case "second" | "seconds":
                total_seconds = number
            case "minute" | "minutes":
                total_seconds = number * 60
            case "hour" | "hours":
                total_seconds = number * 3600
            case "day" | "days":
                total_seconds = number * 86400
            case _:
                return None 

        return number, unit, total_seconds

    def on_save_clicked(self):
        data = self.read_table_to_dict()
        if data is None:
            QMessageBox.warning(self, "Warning", "No ID will be classified.")
        else:
            if self.parent():
                self.parent().set_class_ids_to_classify(data)

        if self.parent():
            
            color = self.get_default_color()
            self.parent().classify.default_bbox_color = color

            address = self.get_default_address()
            self.parent().classify.default_plc_address = address

            max_track_id = self.get_default_max_track_id()
            self.parent().classify.max_track_id_limit = max_track_id
            
            time_reset = self.comboBox_system_reset_time.currentText()
            self.parent().classify.reset_time = self.parse_time_duration(time_reset)
        
        QMessageBox.information(self, "Saved", "Configuration Setting Saved.")

        self._save_data = True

    
    def closeEvent(self, event):
        if not self._load_model:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "You haven't loaded model. Exit without loading?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply == QMessageBox.No:
                event.ignore()
                return
        if not self._save_data:
            reply = QMessageBox.question(
                self,
                "Confirmation",
                "You haven't saved the classify configuration. Exit without saving?",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply == QMessageBox.No:
                event.ignore()
                return
        index = self.comboBox_system_reset_time.currentIndex()
        QSettings("J97Entertainment", "JackApp").setValue("Selected_combo_index", index)

        event.accept()



