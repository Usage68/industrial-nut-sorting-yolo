

from PySide6.QtCore import (QCoreApplication, QMetaObject, QSize, Qt)
from PySide6.QtGui import QFont
from PySide6.QtWidgets import (QComboBox, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QTableWidget, QTableWidgetItem)

class Ui_Dialog(object):
    def setupUi(self, Dialog):
        if not Dialog.objectName():
            Dialog.setObjectName(u"Dialog")
        Dialog.resize(341, 452)
        self.gridLayout = QGridLayout(Dialog)
        self.gridLayout.setObjectName(u"gridLayout")
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_12 = QLabel(Dialog)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setMinimumSize(QSize(55, 0))

        self.horizontalLayout_3.addWidget(self.label_12)

        self.lineEdit_model_link = QLineEdit(Dialog)
        self.lineEdit_model_link.setObjectName(u"lineEdit_model_link")

        self.horizontalLayout_3.addWidget(self.lineEdit_model_link)

        self.button_select_model = QPushButton(Dialog)
        self.button_select_model.setObjectName(u"button_select_model")
        self.button_select_model.setMinimumSize(QSize(25, 0))
        self.button_select_model.setMaximumSize(QSize(25, 16777215))

        self.horizontalLayout_3.addWidget(self.button_select_model)


        self.gridLayout.addLayout(self.horizontalLayout_3, 0, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButton_load = QPushButton(Dialog)
        self.pushButton_load.setObjectName(u"pushButton_load")

        self.horizontalLayout.addWidget(self.pushButton_load)

        self.pushButton_reset = QPushButton(Dialog)
        self.pushButton_reset.setObjectName(u"pushButton_reset")

        self.horizontalLayout.addWidget(self.pushButton_reset)


        self.gridLayout.addLayout(self.horizontalLayout, 1, 0, 1, 1)

        self.label = QLabel(Dialog)
        self.label.setObjectName(u"label")
        self.label.setMinimumSize(QSize(0, 30))
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(10)
        font.setBold(False)
        self.label.setFont(font)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.gridLayout.addWidget(self.label, 2, 0, 1, 1)

        self.tableWidget_id_db = QTableWidget(Dialog)
        if (self.tableWidget_id_db.columnCount() < 3):
            self.tableWidget_id_db.setColumnCount(3)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget_id_db.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget_id_db.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget_id_db.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        self.tableWidget_id_db.setObjectName(u"tableWidget_id_db")

        self.gridLayout.addWidget(self.tableWidget_id_db, 3, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.pushButton_add_row = QPushButton(Dialog)
        self.pushButton_add_row.setObjectName(u"pushButton_add_row")

        self.horizontalLayout_2.addWidget(self.pushButton_add_row)

        self.pushButton_remove_row = QPushButton(Dialog)
        self.pushButton_remove_row.setObjectName(u"pushButton_remove_row")

        self.horizontalLayout_2.addWidget(self.pushButton_remove_row)


        self.gridLayout.addLayout(self.horizontalLayout_2, 4, 0, 1, 1)

        self.horizontalLayout_6 = QHBoxLayout()
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.label_2 = QLabel(Dialog)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_6.addWidget(self.label_2)

        self.lineEdit_default_addess = QLineEdit(Dialog)
        self.lineEdit_default_addess.setObjectName(u"lineEdit_default_addess")
        self.lineEdit_default_addess.setMaximumSize(QSize(85, 16777215))
        self.lineEdit_default_addess.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_6.addWidget(self.lineEdit_default_addess)


        self.gridLayout.addLayout(self.horizontalLayout_6, 5, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.label_4 = QLabel(Dialog)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout_4.addWidget(self.label_4)

        self.lineEdit_default_color = QLineEdit(Dialog)
        self.lineEdit_default_color.setObjectName(u"lineEdit_default_color")
        self.lineEdit_default_color.setMaximumSize(QSize(85, 16777215))
        self.lineEdit_default_color.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_4.addWidget(self.lineEdit_default_color)


        self.gridLayout.addLayout(self.horizontalLayout_4, 6, 0, 1, 1)

        self.horizontalLayout_7 = QHBoxLayout()
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_5 = QLabel(Dialog)
        self.label_5.setObjectName(u"label_5")

        self.horizontalLayout_7.addWidget(self.label_5)

        self.lineEdit_max_track_id = QLineEdit(Dialog)
        self.lineEdit_max_track_id.setObjectName(u"lineEdit_max_track_id")
        self.lineEdit_max_track_id.setMaximumSize(QSize(85, 16777215))
        self.lineEdit_max_track_id.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout_7.addWidget(self.lineEdit_max_track_id)


        self.gridLayout.addLayout(self.horizontalLayout_7, 7, 0, 1, 1)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_3 = QLabel(Dialog)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_5.addWidget(self.label_3)

        self.comboBox_system_reset_time = QComboBox(Dialog)
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.addItem("")
        self.comboBox_system_reset_time.setObjectName(u"comboBox_system_reset_time")
        self.comboBox_system_reset_time.setMaximumSize(QSize(85, 16777215))
        self.comboBox_system_reset_time.setEditable(False)
        self.comboBox_system_reset_time.setInsertPolicy(QComboBox.InsertPolicy.InsertBeforeCurrent)
        self.comboBox_system_reset_time.setSizeAdjustPolicy(QComboBox.SizeAdjustPolicy.AdjustToContents)

        self.horizontalLayout_5.addWidget(self.comboBox_system_reset_time)


        self.gridLayout.addLayout(self.horizontalLayout_5, 8, 0, 1, 1)

        self.pushButton_save_setting = QPushButton(Dialog)
        self.pushButton_save_setting.setObjectName(u"pushButton_save_setting")

        self.gridLayout.addWidget(self.pushButton_save_setting, 9, 0, 1, 1)


        self.retranslateUi(Dialog)

        QMetaObject.connectSlotsByName(Dialog)
    # setupUi

    def retranslateUi(self, Dialog):
        Dialog.setWindowTitle(QCoreApplication.translate("Dialog", u"Dialog", None))
        self.label_12.setText(QCoreApplication.translate("Dialog", u"Model:", None))
        self.button_select_model.setText(QCoreApplication.translate("Dialog", u"...", None))
        self.pushButton_load.setText(QCoreApplication.translate("Dialog", u"Load Model", None))
        self.pushButton_reset.setText(QCoreApplication.translate("Dialog", u"Reset Model", None))
        self.label.setText(QCoreApplication.translate("Dialog", u"Select the ID to be Classified and PLC Sending Address.", None))
        ___qtablewidgetitem = self.tableWidget_id_db.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("Dialog", u"Class ID", None));
        ___qtablewidgetitem1 = self.tableWidget_id_db.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("Dialog", u"PLC_DataBlock", None));
        ___qtablewidgetitem2 = self.tableWidget_id_db.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("Dialog", u"Color", None));
        self.pushButton_add_row.setText(QCoreApplication.translate("Dialog", u"Add Row", None))
        self.pushButton_remove_row.setText(QCoreApplication.translate("Dialog", u"Remove Row", None))
        self.label_2.setText(QCoreApplication.translate("Dialog", u"Default Sending Address (AutoSend):", None))
        self.lineEdit_default_addess.setText(QCoreApplication.translate("Dialog", u"1.0.3", None))
        self.label_4.setText(QCoreApplication.translate("Dialog", u"Default Bounding Box Color:", None))
        self.lineEdit_default_color.setText(QCoreApplication.translate("Dialog", u"Yellow", None))
        self.label_5.setText(QCoreApplication.translate("Dialog", u"MAX Tracking ID:", None))
        self.lineEdit_max_track_id.setText(QCoreApplication.translate("Dialog", u"2000", None))
        self.label_3.setText(QCoreApplication.translate("Dialog", u"Clean Counted ID Set After:", None))
        self.comboBox_system_reset_time.setItemText(0, QCoreApplication.translate("Dialog", u"Never", None))
        self.comboBox_system_reset_time.setItemText(1, QCoreApplication.translate("Dialog", u"1 minute", None))
        self.comboBox_system_reset_time.setItemText(2, QCoreApplication.translate("Dialog", u"5 minutes", None))
        self.comboBox_system_reset_time.setItemText(3, QCoreApplication.translate("Dialog", u"30 minutes", None))
        self.comboBox_system_reset_time.setItemText(4, QCoreApplication.translate("Dialog", u"1 hour", None))
        self.comboBox_system_reset_time.setItemText(5, QCoreApplication.translate("Dialog", u"2 hours", None))
        self.comboBox_system_reset_time.setItemText(6, QCoreApplication.translate("Dialog", u"6 hours", None))
        self.comboBox_system_reset_time.setItemText(7, QCoreApplication.translate("Dialog", u"1 days", None))

        self.pushButton_save_setting.setText(QCoreApplication.translate("Dialog", u"Save", None))
    # retranslateUi

