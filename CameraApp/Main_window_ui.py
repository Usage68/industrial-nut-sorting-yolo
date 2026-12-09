

from PySide6.QtCore import (QCoreApplication, QMetaObject, QRect, QSize, Qt)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QComboBox, QGroupBox, QHBoxLayout,
    QLabel, QLineEdit, QMenuBar,
    QPlainTextEdit, QPushButton, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(831, 793)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_4 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_15 = QHBoxLayout()
        self.horizontalLayout_15.setObjectName(u"horizontalLayout_15")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 0))
        self.groupBox.setMaximumSize(QSize(205, 16777215))
        self.groupBox.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout = QVBoxLayout(self.groupBox)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButton_start_camera = QPushButton(self.groupBox)
        self.pushButton_start_camera.setObjectName(u"pushButton_start_camera")
        self.pushButton_start_camera.setMinimumSize(QSize(60, 24))
        self.pushButton_start_camera.setMaximumSize(QSize(60, 24))

        self.horizontalLayout.addWidget(self.pushButton_start_camera)

        self.pushButton_stop_camera = QPushButton(self.groupBox)
        self.pushButton_stop_camera.setObjectName(u"pushButton_stop_camera")
        self.pushButton_stop_camera.setMinimumSize(QSize(60, 24))
        self.pushButton_stop_camera.setMaximumSize(QSize(60, 24))

        self.horizontalLayout.addWidget(self.pushButton_stop_camera)

        self.pushButton_change_camera = QPushButton(self.groupBox)
        self.pushButton_change_camera.setObjectName(u"pushButton_change_camera")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.pushButton_change_camera.sizePolicy().hasHeightForWidth())
        self.pushButton_change_camera.setSizePolicy(sizePolicy)
        self.pushButton_change_camera.setMinimumSize(QSize(20, 24))
        self.pushButton_change_camera.setMaximumSize(QSize(20, 24))

        self.horizontalLayout.addWidget(self.pushButton_change_camera)

        self.label_id_camera = QLabel(self.groupBox)
        self.label_id_camera.setObjectName(u"label_id_camera")

        self.horizontalLayout.addWidget(self.label_id_camera)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")
        font = QFont()
        font.setPointSize(10)
        self.label.setFont(font)

        self.verticalLayout.addWidget(self.label)

        self.comboBox_resolution = QComboBox(self.groupBox)
        self.comboBox_resolution.addItem("")
        self.comboBox_resolution.addItem("")
        self.comboBox_resolution.addItem("")
        self.comboBox_resolution.setObjectName(u"comboBox_resolution")
        self.comboBox_resolution.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.verticalLayout.addWidget(self.comboBox_resolution)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_3 = QLabel(self.groupBox)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font)

        self.horizontalLayout_2.addWidget(self.label_3)

        self.pushButton_save_folder = QPushButton(self.groupBox)
        self.pushButton_save_folder.setObjectName(u"pushButton_save_folder")
        self.pushButton_save_folder.setMinimumSize(QSize(25, 0))
        self.pushButton_save_folder.setMaximumSize(QSize(25, 16777215))

        self.horizontalLayout_2.addWidget(self.pushButton_save_folder)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.lineEdit_save_folder = QLineEdit(self.groupBox)
        self.lineEdit_save_folder.setObjectName(u"lineEdit_save_folder")

        self.verticalLayout.addWidget(self.lineEdit_save_folder)

        self.pushButton_capture = QPushButton(self.groupBox)
        self.pushButton_capture.setObjectName(u"pushButton_capture")

        self.verticalLayout.addWidget(self.pushButton_capture)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.pushButton_auto_cap = QPushButton(self.groupBox)
        self.pushButton_auto_cap.setObjectName(u"pushButton_auto_cap")

        self.horizontalLayout_5.addWidget(self.pushButton_auto_cap)

        self.pushButton_stop_autocap = QPushButton(self.groupBox)
        self.pushButton_stop_autocap.setObjectName(u"pushButton_stop_autocap")

        self.horizontalLayout_5.addWidget(self.pushButton_stop_autocap)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.pushButton_start_record = QPushButton(self.groupBox)
        self.pushButton_start_record.setObjectName(u"pushButton_start_record")

        self.verticalLayout.addWidget(self.pushButton_start_record)

        self.pushButton_stop_record = QPushButton(self.groupBox)
        self.pushButton_stop_record.setObjectName(u"pushButton_stop_record")

        self.verticalLayout.addWidget(self.pushButton_stop_record)


        self.verticalLayout_2.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMinimumSize(QSize(0, 0))
        self.groupBox_2.setMaximumSize(QSize(205, 16777215))
        self.groupBox_2.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_7 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_2 = QLabel(self.groupBox_2)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMinimumSize(QSize(28, 0))

        self.horizontalLayout_7.addWidget(self.label_2)

        self.lineEdit_ip_plc = QLineEdit(self.groupBox_2)
        self.lineEdit_ip_plc.setObjectName(u"lineEdit_ip_plc")
        self.lineEdit_ip_plc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.lineEdit_ip_plc)


        self.verticalLayout_7.addLayout(self.horizontalLayout_7)

        self.horizontalLayout_8 = QHBoxLayout()
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_8.addWidget(self.label_4)

        self.lineEdit_rack = QLineEdit(self.groupBox_2)
        self.lineEdit_rack.setObjectName(u"lineEdit_rack")
        self.lineEdit_rack.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lineEdit_rack)

        self.label_5 = QLabel(self.groupBox_2)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_8.addWidget(self.label_5)

        self.lineEdit_slot = QLineEdit(self.groupBox_2)
        self.lineEdit_slot.setObjectName(u"lineEdit_slot")
        self.lineEdit_slot.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_8.addWidget(self.lineEdit_slot)


        self.verticalLayout_7.addLayout(self.horizontalLayout_8)

        self.horizontalLayout_9 = QHBoxLayout()
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.pushButton_connect_plc = QPushButton(self.groupBox_2)
        self.pushButton_connect_plc.setObjectName(u"pushButton_connect_plc")

        self.horizontalLayout_9.addWidget(self.pushButton_connect_plc)

        self.pushButton_disconnect_plc = QPushButton(self.groupBox_2)
        self.pushButton_disconnect_plc.setObjectName(u"pushButton_disconnect_plc")

        self.horizontalLayout_9.addWidget(self.pushButton_disconnect_plc)


        self.verticalLayout_7.addLayout(self.horizontalLayout_9)

        self.horizontalLayout_10 = QHBoxLayout()
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_9 = QLabel(self.groupBox_2)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setMinimumSize(QSize(65, 20))
        self.label_9.setMaximumSize(QSize(65, 20))
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_10.addWidget(self.label_9)

        self.label_status_plc = QLabel(self.groupBox_2)
        self.label_status_plc.setObjectName(u"label_status_plc")
        self.label_status_plc.setMinimumSize(QSize(0, 20))
        self.label_status_plc.setMaximumSize(QSize(16777215, 20))
        self.label_status_plc.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_10.addWidget(self.label_status_plc)


        self.verticalLayout_7.addLayout(self.horizontalLayout_10)


        self.verticalLayout_2.addWidget(self.groupBox_2)

        self.groupBox_6 = QGroupBox(self.centralwidget)
        self.groupBox_6.setObjectName(u"groupBox_6")
        self.groupBox_6.setMinimumSize(QSize(0, 0))
        self.groupBox_6.setMaximumSize(QSize(205, 16777215))
        self.groupBox_6.setFont(font)
        self.groupBox_6.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_8 = QVBoxLayout(self.groupBox_6)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.horizontalLayout_11 = QHBoxLayout()
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.pushButton_start_conveyor = QPushButton(self.groupBox_6)
        self.pushButton_start_conveyor.setObjectName(u"pushButton_start_conveyor")

        self.horizontalLayout_11.addWidget(self.pushButton_start_conveyor)

        self.pushButton_stop_conveyor = QPushButton(self.groupBox_6)
        self.pushButton_stop_conveyor.setObjectName(u"pushButton_stop_conveyor")

        self.horizontalLayout_11.addWidget(self.pushButton_stop_conveyor)


        self.verticalLayout_8.addLayout(self.horizontalLayout_11)

        self.label_15 = QLabel(self.groupBox_6)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_8.addWidget(self.label_15)

        self.horizontalLayout_12 = QHBoxLayout()
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.lineEdit_DB_start_conveyor = QLineEdit(self.groupBox_6)
        self.lineEdit_DB_start_conveyor.setObjectName(u"lineEdit_DB_start_conveyor")
        self.lineEdit_DB_start_conveyor.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_12.addWidget(self.lineEdit_DB_start_conveyor)

        self.lineEdit_DB_stop_conveyor = QLineEdit(self.groupBox_6)
        self.lineEdit_DB_stop_conveyor.setObjectName(u"lineEdit_DB_stop_conveyor")
        self.lineEdit_DB_stop_conveyor.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_12.addWidget(self.lineEdit_DB_stop_conveyor)


        self.verticalLayout_8.addLayout(self.horizontalLayout_12)

        self.horizontalLayout_13 = QHBoxLayout()
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_17 = QLabel(self.groupBox_6)
        self.label_17.setObjectName(u"label_17")
        self.label_17.setMinimumSize(QSize(65, 20))
        self.label_17.setMaximumSize(QSize(100, 20))
        self.label_17.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_13.addWidget(self.label_17)

        self.label_status_conveyor = QLabel(self.groupBox_6)
        self.label_status_conveyor.setObjectName(u"label_status_conveyor")
        self.label_status_conveyor.setMinimumSize(QSize(0, 20))
        self.label_status_conveyor.setMaximumSize(QSize(16777215, 20))
        self.label_status_conveyor.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_13.addWidget(self.label_status_conveyor)


        self.verticalLayout_8.addLayout(self.horizontalLayout_13)


        self.verticalLayout_2.addWidget(self.groupBox_6)


        self.horizontalLayout_15.addLayout(self.verticalLayout_2)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupBox_7 = QGroupBox(self.centralwidget)
        self.groupBox_7.setObjectName(u"groupBox_7")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.groupBox_7.sizePolicy().hasHeightForWidth())
        self.groupBox_7.setSizePolicy(sizePolicy1)
        self.groupBox_7.setMinimumSize(QSize(600, 420))
        self.groupBox_7.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.horizontalLayout_19 = QHBoxLayout(self.groupBox_7)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.frame = QLabel(self.groupBox_7)
        self.frame.setObjectName(u"frame")
        sizePolicy1.setHeightForWidth(self.frame.sizePolicy().hasHeightForWidth())
        self.frame.setSizePolicy(sizePolicy1)
        self.frame.setMinimumSize(QSize(0, 0))
        self.frame.setMaximumSize(QSize(16777215, 16777215))
        self.frame.setScaledContents(False)

        self.horizontalLayout_19.addWidget(self.frame)


        self.verticalLayout_3.addWidget(self.groupBox_7)

        self.horizontalLayout_14 = QHBoxLayout()
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setMinimumSize(QSize(0, 0))
        self.groupBox_3.setMaximumSize(QSize(365, 16777215))
        self.groupBox_3.setFont(font)
        self.groupBox_3.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_5 = QVBoxLayout(self.groupBox_3)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.horizontalLayout_18 = QHBoxLayout()
        self.horizontalLayout_18.setObjectName(u"horizontalLayout_18")
        self.label_18 = QLabel(self.groupBox_3)
        self.label_18.setObjectName(u"label_18")
        self.label_18.setMinimumSize(QSize(41, 0))

        self.horizontalLayout_18.addWidget(self.label_18)

        self.lineEdit_test_link = QLineEdit(self.groupBox_3)
        self.lineEdit_test_link.setObjectName(u"lineEdit_test_link")

        self.horizontalLayout_18.addWidget(self.lineEdit_test_link)

        self.pushButton_select_test_video = QPushButton(self.groupBox_3)
        self.pushButton_select_test_video.setObjectName(u"pushButton_select_test_video")
        self.pushButton_select_test_video.setMinimumSize(QSize(25, 0))
        self.pushButton_select_test_video.setMaximumSize(QSize(25, 16777215))

        self.horizontalLayout_18.addWidget(self.pushButton_select_test_video)


        self.verticalLayout_5.addLayout(self.horizontalLayout_18)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.pushButton_test_mode = QPushButton(self.groupBox_3)
        self.pushButton_test_mode.setObjectName(u"pushButton_test_mode")

        self.horizontalLayout_3.addWidget(self.pushButton_test_mode)

        self.pushButton_stop_test = QPushButton(self.groupBox_3)
        self.pushButton_stop_test.setObjectName(u"pushButton_stop_test")

        self.horizontalLayout_3.addWidget(self.pushButton_stop_test)


        self.verticalLayout_5.addLayout(self.horizontalLayout_3)

        self.horizontalLayout_22 = QHBoxLayout()
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.label_11 = QLabel(self.groupBox_3)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setMaximumSize(QSize(16777215, 20))
        self.label_11.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_22.addWidget(self.label_11)


        self.verticalLayout_5.addLayout(self.horizontalLayout_22)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton_setting = QPushButton(self.groupBox_3)
        self.pushButton_setting.setObjectName(u"pushButton_setting")

        self.horizontalLayout_4.addWidget(self.pushButton_setting)

        self.pushButton_start_classify = QPushButton(self.groupBox_3)
        self.pushButton_start_classify.setObjectName(u"pushButton_start_classify")

        self.horizontalLayout_4.addWidget(self.pushButton_start_classify)

        self.pushButton_stop_classify = QPushButton(self.groupBox_3)
        self.pushButton_stop_classify.setObjectName(u"pushButton_stop_classify")

        self.horizontalLayout_4.addWidget(self.pushButton_stop_classify)


        self.verticalLayout_5.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_10 = QLabel(self.groupBox_3)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setMinimumSize(QSize(65, 20))
        self.label_10.setMaximumSize(QSize(200, 20))
        self.label_10.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_6.addWidget(self.label_10)

        self.label_status_classify = QLabel(self.groupBox_3)
        self.label_status_classify.setObjectName(u"label_status_classify")
        self.label_status_classify.setMinimumSize(QSize(0, 20))
        self.label_status_classify.setMaximumSize(QSize(16777215, 40))
        self.label_status_classify.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_6.addWidget(self.label_status_classify)


        self.verticalLayout_5.addLayout(self.horizontalLayout_6)


        self.horizontalLayout_14.addWidget(self.groupBox_3)

        self.groupBox_5 = QGroupBox(self.centralwidget)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.groupBox_5.setMinimumSize(QSize(230, 0))
        self.groupBox_5.setMaximumSize(QSize(16777215, 16777215))
        self.groupBox_5.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.verticalLayout_6 = QVBoxLayout(self.groupBox_5)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_crop = QLabel(self.groupBox_5)
        self.label_crop.setObjectName(u"label_crop")
        self.label_crop.setMinimumSize(QSize(0, 150))
        self.label_crop.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_6.addWidget(self.label_crop)

        self.horizontalLayout_16 = QHBoxLayout()
        self.horizontalLayout_16.setObjectName(u"horizontalLayout_16")
        self.label_14 = QLabel(self.groupBox_5)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_16.addWidget(self.label_14)

        self.label_type = QLabel(self.groupBox_5)
        self.label_type.setObjectName(u"label_type")
        self.label_type.setMinimumSize(QSize(160, 0))
        self.label_type.setMaximumSize(QSize(16777215, 16777215))
        self.label_type.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_16.addWidget(self.label_type)


        self.verticalLayout_6.addLayout(self.horizontalLayout_16)

        self.horizontalLayout_17 = QHBoxLayout()
        self.horizontalLayout_17.setObjectName(u"horizontalLayout_17")
        self.label_16 = QLabel(self.groupBox_5)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_17.addWidget(self.label_16)

        self.label_send_toDB = QLabel(self.groupBox_5)
        self.label_send_toDB.setObjectName(u"label_send_toDB")
        self.label_send_toDB.setMinimumSize(QSize(160, 0))
        self.label_send_toDB.setMaximumSize(QSize(16777215, 16777215))
        self.label_send_toDB.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_17.addWidget(self.label_send_toDB)


        self.verticalLayout_6.addLayout(self.horizontalLayout_17)


        self.horizontalLayout_14.addWidget(self.groupBox_5)


        self.verticalLayout_3.addLayout(self.horizontalLayout_14)


        self.horizontalLayout_15.addLayout(self.verticalLayout_3)


        self.verticalLayout_4.addLayout(self.horizontalLayout_15)

        self.plainTextEdit_log = QPlainTextEdit(self.centralwidget)
        self.plainTextEdit_log.setObjectName(u"plainTextEdit_log")
        self.plainTextEdit_log.setMaximumSize(QSize(16777215, 60))

        self.verticalLayout_4.addWidget(self.plainTextEdit_log)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 831, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"CAMERA", None))
        self.pushButton_start_camera.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.pushButton_stop_camera.setText(QCoreApplication.translate("MainWindow", u"Reset", None))
        self.pushButton_change_camera.setText(QCoreApplication.translate("MainWindow", u"\u2192", None))
        self.label_id_camera.setText("")
        self.label.setText(QCoreApplication.translate("MainWindow", u"Resolution:", None))
        self.comboBox_resolution.setItemText(0, QCoreApplication.translate("MainWindow", u"640x480", None))
        self.comboBox_resolution.setItemText(1, QCoreApplication.translate("MainWindow", u"1280x720", None))
        self.comboBox_resolution.setItemText(2, QCoreApplication.translate("MainWindow", u"1920x1080", None))

        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Save Folder:", None))
        self.pushButton_save_folder.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.pushButton_capture.setText(QCoreApplication.translate("MainWindow", u"Capture", None))
        self.pushButton_auto_cap.setText(QCoreApplication.translate("MainWindow", u"AutoCap", None))
        self.pushButton_stop_autocap.setText(QCoreApplication.translate("MainWindow", u"StopAutoCap", None))
        self.pushButton_start_record.setText(QCoreApplication.translate("MainWindow", u"Record", None))
        self.pushButton_stop_record.setText(QCoreApplication.translate("MainWindow", u"Stop Record", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"PLC", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"IP:", None))
        self.lineEdit_ip_plc.setText(QCoreApplication.translate("MainWindow", u"192.168.0.1", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Rack:", None))
        self.lineEdit_rack.setText(QCoreApplication.translate("MainWindow", u"0", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Slot:", None))
        self.lineEdit_slot.setText(QCoreApplication.translate("MainWindow", u"1", None))
        self.pushButton_connect_plc.setText(QCoreApplication.translate("MainWindow", u"Connect", None))
        self.pushButton_disconnect_plc.setText(QCoreApplication.translate("MainWindow", u"Disconnect", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Status:", None))
        self.label_status_plc.setText(QCoreApplication.translate("MainWindow", u"Disconnected", None))
        self.groupBox_6.setTitle(QCoreApplication.translate("MainWindow", u"Conveyor", None))
        self.pushButton_start_conveyor.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.pushButton_stop_conveyor.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"PLC DB Start/Stop", None))
        self.lineEdit_DB_start_conveyor.setText(QCoreApplication.translate("MainWindow", u"2.0.0", None))
        self.lineEdit_DB_stop_conveyor.setText(QCoreApplication.translate("MainWindow", u"2.0.1", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"Status:", None))
        self.label_status_conveyor.setText(QCoreApplication.translate("MainWindow", u"OFF", None))
        self.groupBox_7.setTitle(QCoreApplication.translate("MainWindow", u"+", None))
        self.frame.setText("")
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"Classification", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Test Path:", None))
        self.pushButton_select_test_video.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.pushButton_test_mode.setText(QCoreApplication.translate("MainWindow", u"Start Test", None))
        self.pushButton_stop_test.setText(QCoreApplication.translate("MainWindow", u"Stop Test", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Auto Send Signal To PLC (Class ID -> DB)", None))
        self.pushButton_setting.setText(QCoreApplication.translate("MainWindow", u"Setting", None))
        self.pushButton_start_classify.setText(QCoreApplication.translate("MainWindow", u"Start", None))
        self.pushButton_stop_classify.setText(QCoreApplication.translate("MainWindow", u"Stop", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Classify Status:", None))
        self.label_status_classify.setText(QCoreApplication.translate("MainWindow", u"OFF", None))
        self.groupBox_5.setTitle(QCoreApplication.translate("MainWindow", u"Result", None))
        self.label_crop.setText("")
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Type", None))
        self.label_type.setText(QCoreApplication.translate("MainWindow", u"N/A", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Send To: ", None))
        self.label_send_toDB.setText(QCoreApplication.translate("MainWindow", u"N/A", None))
    # retranslateUi

