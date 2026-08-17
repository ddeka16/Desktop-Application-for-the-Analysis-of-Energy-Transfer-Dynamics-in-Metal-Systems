# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Window2.ui'
##
## Created by: Qt User Interface Compiler version 6.9.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_Window2(object):
    def setupUi(self, Window2):
        if not Window2.objectName():
            Window2.setObjectName(u"Window2")
        Window2.resize(1600, 662)
        palette = QPalette()
        brush = QBrush(QColor(66, 66, 66, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        Window2.setPalette(palette)
        self.centralwidget = QWidget(Window2)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.widget_4 = QWidget(self.widget)
        self.widget_4.setObjectName(u"widget_4")
        self.verticalLayout_2 = QVBoxLayout(self.widget_4)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.groupBox = QGroupBox(self.widget_4)
        self.groupBox.setObjectName(u"groupBox")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
        self.groupBox.setSizePolicy(sizePolicy)
        palette1 = QPalette()
        brush1 = QBrush(QColor(250, 138, 0, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette1.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette1.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox.setPalette(palette1)
        font = QFont()
        font.setPointSize(11)
        self.groupBox.setFont(font)
        self.horizontalLayout_3 = QHBoxLayout(self.groupBox)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.widget_6 = QWidget(self.groupBox)
        self.widget_6.setObjectName(u"widget_6")
        self.verticalLayout_3 = QVBoxLayout(self.widget_6)
        self.verticalLayout_3.setSpacing(6)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(-1, 1, -1, 10)
        self.label = QLabel(self.widget_6)
        self.label.setObjectName(u"label")
        font1 = QFont()
        font1.setPointSize(9)
        self.label.setFont(font1)

        self.verticalLayout_3.addWidget(self.label)

        self.laser_energy_input = QLineEdit(self.widget_6)
        self.laser_energy_input.setObjectName(u"laser_energy_input")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.laser_energy_input.sizePolicy().hasHeightForWidth())
        self.laser_energy_input.setSizePolicy(sizePolicy1)
        self.laser_energy_input.setFont(font1)
        self.laser_energy_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_3.addWidget(self.laser_energy_input)

        self.label_2 = QLabel(self.widget_6)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_2)

        self.pulse_duration_input = QLineEdit(self.widget_6)
        self.pulse_duration_input.setObjectName(u"pulse_duration_input")
        sizePolicy1.setHeightForWidth(self.pulse_duration_input.sizePolicy().hasHeightForWidth())
        self.pulse_duration_input.setSizePolicy(sizePolicy1)
        self.pulse_duration_input.setFont(font1)
        self.pulse_duration_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_3.addWidget(self.pulse_duration_input)

        self.label_3 = QLabel(self.widget_6)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_3)

        self.laser_radius_input = QLineEdit(self.widget_6)
        self.laser_radius_input.setObjectName(u"laser_radius_input")
        sizePolicy1.setHeightForWidth(self.laser_radius_input.sizePolicy().hasHeightForWidth())
        self.laser_radius_input.setSizePolicy(sizePolicy1)
        self.laser_radius_input.setFont(font1)
        self.laser_radius_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_3.addWidget(self.laser_radius_input)

        self.label_4 = QLabel(self.widget_6)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font1)

        self.verticalLayout_3.addWidget(self.label_4)

        self.lattice_layer_input = QLineEdit(self.widget_6)
        self.lattice_layer_input.setObjectName(u"lattice_layer_input")
        sizePolicy1.setHeightForWidth(self.lattice_layer_input.sizePolicy().hasHeightForWidth())
        self.lattice_layer_input.setSizePolicy(sizePolicy1)
        self.lattice_layer_input.setFont(font1)
        self.lattice_layer_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_3.addWidget(self.lattice_layer_input)


        self.horizontalLayout_3.addWidget(self.widget_6)

        self.widget_7 = QWidget(self.groupBox)
        self.widget_7.setObjectName(u"widget_7")
        self.verticalLayout_4 = QVBoxLayout(self.widget_7)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_8 = QLabel(self.widget_7)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font1)

        self.verticalLayout_4.addWidget(self.label_8)

        self.label_9 = QLabel(self.widget_7)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font1)

        self.verticalLayout_4.addWidget(self.label_9)

        self.label_10 = QLabel(self.widget_7)
        self.label_10.setObjectName(u"label_10")
        self.label_10.setFont(font1)

        self.verticalLayout_4.addWidget(self.label_10)

        self.widget_8 = QWidget(self.widget_7)
        self.widget_8.setObjectName(u"widget_8")

        self.verticalLayout_4.addWidget(self.widget_8)


        self.horizontalLayout_3.addWidget(self.widget_7)


        self.verticalLayout_2.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.widget_4)
        self.groupBox_2.setObjectName(u"groupBox_2")
        palette2 = QPalette()
        palette2.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette2.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox_2.setPalette(palette2)
        self.groupBox_2.setFont(font)
        self.horizontalLayout_4 = QHBoxLayout(self.groupBox_2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.widget_9 = QWidget(self.groupBox_2)
        self.widget_9.setObjectName(u"widget_9")
        self.verticalLayout_6 = QVBoxLayout(self.widget_9)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(-1, 2, -1, -1)
        self.label_5 = QLabel(self.widget_9)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_5)

        self.absorption_coef_input = QLineEdit(self.widget_9)
        self.absorption_coef_input.setObjectName(u"absorption_coef_input")
        sizePolicy1.setHeightForWidth(self.absorption_coef_input.sizePolicy().hasHeightForWidth())
        self.absorption_coef_input.setSizePolicy(sizePolicy1)
        self.absorption_coef_input.setFont(font1)
        self.absorption_coef_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_6.addWidget(self.absorption_coef_input)

        self.label_6 = QLabel(self.widget_9)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font1)

        self.verticalLayout_6.addWidget(self.label_6)

        self.reflectance_input = QLineEdit(self.widget_9)
        self.reflectance_input.setObjectName(u"reflectance_input")
        sizePolicy1.setHeightForWidth(self.reflectance_input.sizePolicy().hasHeightForWidth())
        self.reflectance_input.setSizePolicy(sizePolicy1)
        self.reflectance_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_6.addWidget(self.reflectance_input)


        self.horizontalLayout_4.addWidget(self.widget_9)

        self.widget_10 = QWidget(self.groupBox_2)
        self.widget_10.setObjectName(u"widget_10")
        self.verticalLayout_5 = QVBoxLayout(self.widget_10)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label_11 = QLabel(self.widget_10)
        self.label_11.setObjectName(u"label_11")
        self.label_11.setFont(font1)

        self.verticalLayout_5.addWidget(self.label_11)

        self.widget_13 = QWidget(self.widget_10)
        self.widget_13.setObjectName(u"widget_13")

        self.verticalLayout_5.addWidget(self.widget_13)


        self.horizontalLayout_4.addWidget(self.widget_10)


        self.verticalLayout_2.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(self.widget_4)
        self.groupBox_3.setObjectName(u"groupBox_3")
        palette3 = QPalette()
        palette3.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette3.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox_3.setPalette(palette3)
        self.groupBox_3.setFont(font)
        self.horizontalLayout_5 = QHBoxLayout(self.groupBox_3)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.widget_11 = QWidget(self.groupBox_3)
        self.widget_11.setObjectName(u"widget_11")
        self.verticalLayout_7 = QVBoxLayout(self.widget_11)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(-1, 2, -1, -1)
        self.label_12 = QLabel(self.widget_11)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_12)

        self.measure_time_input = QLineEdit(self.widget_11)
        self.measure_time_input.setObjectName(u"measure_time_input")
        sizePolicy1.setHeightForWidth(self.measure_time_input.sizePolicy().hasHeightForWidth())
        self.measure_time_input.setSizePolicy(sizePolicy1)
        self.measure_time_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")

        self.verticalLayout_7.addWidget(self.measure_time_input)


        self.horizontalLayout_5.addWidget(self.widget_11)

        self.widget_12 = QWidget(self.groupBox_3)
        self.widget_12.setObjectName(u"widget_12")
        self.verticalLayout_8 = QVBoxLayout(self.widget_12)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.label_13 = QLabel(self.widget_12)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_13)


        self.horizontalLayout_5.addWidget(self.widget_12)


        self.verticalLayout_2.addWidget(self.groupBox_3)

        self.verticalLayout_2.setStretch(0, 1)

        self.horizontalLayout_2.addWidget(self.widget_4)

        self.widget_5 = QWidget(self.widget)
        self.widget_5.setObjectName(u"widget_5")
        self.horizontalLayout_6 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.graph = QWidget(self.widget_5)
        self.graph.setObjectName(u"graph")

        self.horizontalLayout_6.addWidget(self.graph)

        self.graph2 = QWidget(self.widget_5)
        self.graph2.setObjectName(u"graph2")

        self.horizontalLayout_6.addWidget(self.graph2)


        self.horizontalLayout_2.addWidget(self.widget_5)

        self.horizontalLayout_2.setStretch(1, 1)

        self.verticalLayout.addWidget(self.widget)

        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        self.widget_2.setMinimumSize(QSize(0, 20))
        self.label_7 = QLabel(self.widget_2)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(10, 0, 151, 16))
        palette4 = QPalette()
        palette4.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette4.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_7.setPalette(palette4)
        self.label_7.setFont(font1)

        self.verticalLayout.addWidget(self.widget_2)

        self.widget_3 = QWidget(self.centralwidget)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(0, 50))
        self.horizontalLayout = QHBoxLayout(self.widget_3)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.set_nickel_button = QPushButton(self.widget_3)
        self.set_nickel_button.setObjectName(u"set_nickel_button")
        self.set_nickel_button.setMinimumSize(QSize(0, 25))
        self.set_nickel_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_nickel_button)

        self.set_cobalt_button = QPushButton(self.widget_3)
        self.set_cobalt_button.setObjectName(u"set_cobalt_button")
        self.set_cobalt_button.setMinimumSize(QSize(0, 25))
        self.set_cobalt_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_cobalt_button)

        self.set_gadolin_button = QPushButton(self.widget_3)
        self.set_gadolin_button.setObjectName(u"set_gadolin_button")
        self.set_gadolin_button.setMinimumSize(QSize(0, 25))
        self.set_gadolin_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_gadolin_button)

        self.horizontalSpacer = QSpacerItem(500, 20, QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.back_button = QPushButton(self.widget_3)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setMinimumSize(QSize(0, 25))
        self.back_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.back_button)

        self.reset_button = QPushButton(self.widget_3)
        self.reset_button.setObjectName(u"reset_button")
        self.reset_button.setMinimumSize(QSize(0, 25))
        self.reset_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.reset_button)

        self.simulate_button = QPushButton(self.widget_3)
        self.simulate_button.setObjectName(u"simulate_button")
        self.simulate_button.setMinimumSize(QSize(0, 25))
        self.simulate_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.simulate_button)


        self.verticalLayout.addWidget(self.widget_3)

        self.verticalLayout.setStretch(0, 1)
        Window2.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Window2)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1600, 22))
        Window2.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Window2)
        self.statusbar.setObjectName(u"statusbar")
        Window2.setStatusBar(self.statusbar)

        self.retranslateUi(Window2)

        QMetaObject.connectSlotsByName(Window2)
    # setupUi

    def retranslateUi(self, Window2):
        Window2.setWindowTitle(QCoreApplication.translate("Window2", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("Window2", u"Parametry lasera", None))
        self.label.setText(QCoreApplication.translate("Window2", u"G\u0119sto\u015b\u0107 energii", None))
        self.label_2.setText(QCoreApplication.translate("Window2", u"Czas trwania", None))
        self.label_3.setText(QCoreApplication.translate("Window2", u"Promie\u0144", None))
        self.label_4.setText(QCoreApplication.translate("Window2", u"G\u0142\u0119boko\u015b\u0107 padania", None))
        self.label_8.setText(QCoreApplication.translate("Window2", u"<html><head/><body><p><span style=\" color:#fa8a00;\">J m </span><span style=\" color:#fa8a00; vertical-align:super;\">-2</span></p></body></html>", None))
        self.label_9.setText(QCoreApplication.translate("Window2", u"fs", None))
        self.label_10.setText(QCoreApplication.translate("Window2", u"\u00b5m", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Window2", u"Parametry materia\u0142u", None))
        self.label_5.setText(QCoreApplication.translate("Window2", u"Wsp\u00f3\u0142czynnik absorpcji", None))
        self.label_6.setText(QCoreApplication.translate("Window2", u"Wsp\u00f3\u0142czynnik odbicia", None))
        self.label_11.setText(QCoreApplication.translate("Window2", u"\u00b5m", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Window2", u"Parametry symulacji", None))
        self.label_12.setText(QCoreApplication.translate("Window2", u"Czas pomiaru", None))
        self.label_13.setText(QCoreApplication.translate("Window2", u"fs", None))
        self.label_7.setText(QCoreApplication.translate("Window2", u"Ustaw domy\u015blne warto\u015bci", None))
        self.set_nickel_button.setText(QCoreApplication.translate("Window2", u"Nikiel", None))
        self.set_cobalt_button.setText(QCoreApplication.translate("Window2", u"Kobalt", None))
        self.set_gadolin_button.setText(QCoreApplication.translate("Window2", u"Gadolin", None))
        self.back_button.setText(QCoreApplication.translate("Window2", u"Powr\u00f3t", None))
        self.reset_button.setText(QCoreApplication.translate("Window2", u"Reset danych", None))
        self.simulate_button.setText(QCoreApplication.translate("Window2", u"Symuluj", None))
    # retranslateUi

