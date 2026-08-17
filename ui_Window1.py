# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'Window1.ui'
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

class Ui_Window1(object):
    def setupUi(self, Window1):
        if not Window1.objectName():
            Window1.setObjectName(u"Window1")
        Window1.resize(1410, 960)
        palette = QPalette()
        brush = QBrush(QColor(66, 66, 66, 255))
        brush.setStyle(Qt.BrushStyle.SolidPattern)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        Window1.setPalette(palette)
        font = QFont()
        font.setPointSize(11)
        Window1.setFont(font)
        self.centralwidget = QWidget(Window1)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Ignored)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.widget.sizePolicy().hasHeightForWidth())
        self.widget.setSizePolicy(sizePolicy)
        self.horizontalLayout_2 = QHBoxLayout(self.widget)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.widget_4 = QWidget(self.widget)
        self.widget_4.setObjectName(u"widget_4")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_4.sizePolicy().hasHeightForWidth())
        self.widget_4.setSizePolicy(sizePolicy1)
        self.verticalLayout_4 = QVBoxLayout(self.widget_4)
        self.verticalLayout_4.setSpacing(2)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(-1, 1, -1, 1)
        self.groupBox = QGroupBox(self.widget_4)
        self.groupBox.setObjectName(u"groupBox")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
        self.groupBox.setSizePolicy(sizePolicy2)
        palette1 = QPalette()
        brush1 = QBrush(QColor(250, 138, 0, 255))
        brush1.setStyle(Qt.BrushStyle.SolidPattern)
        palette1.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette1.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox.setPalette(palette1)
        self.horizontalLayout_5 = QHBoxLayout(self.groupBox)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(-1, 2, -1, 2)
        self.widget_6 = QWidget(self.groupBox)
        self.widget_6.setObjectName(u"widget_6")
        self.verticalLayout_5 = QVBoxLayout(self.widget_6)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.label = QLabel(self.widget_6)
        self.label.setObjectName(u"label")
        palette2 = QPalette()
        palette2.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette2.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette2.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        palette2.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        self.label.setPalette(palette2)
        font1 = QFont()
        font1.setPointSize(9)
        self.label.setFont(font1)
        self.label.setStyleSheet(u"")

        self.verticalLayout_5.addWidget(self.label)

        self.gel_input = QLineEdit(self.widget_6)
        self.gel_input.setObjectName(u"gel_input")
        self.gel_input.setMinimumSize(QSize(0, 16))
        self.gel_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.gel_input.setMaxLength(32768)
        self.gel_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_5.addWidget(self.gel_input)

        self.label_5 = QLabel(self.widget_6)
        self.label_5.setObjectName(u"label_5")
        palette3 = QPalette()
        palette3.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette3.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_5.setPalette(palette3)
        self.label_5.setFont(font1)

        self.verticalLayout_5.addWidget(self.label_5)

        self.ges_input = QLineEdit(self.widget_6)
        self.ges_input.setObjectName(u"ges_input")
        self.ges_input.setMinimumSize(QSize(0, 16))
        self.ges_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.ges_input.setMaxLength(32768)
        self.ges_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_5.addWidget(self.ges_input)

        self.label_6 = QLabel(self.widget_6)
        self.label_6.setObjectName(u"label_6")
        palette4 = QPalette()
        palette4.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette4.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_6.setPalette(palette4)
        self.label_6.setFont(font1)

        self.verticalLayout_5.addWidget(self.label_6)

        self.gsl_input = QLineEdit(self.widget_6)
        self.gsl_input.setObjectName(u"gsl_input")
        self.gsl_input.setMinimumSize(QSize(0, 16))
        self.gsl_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.gsl_input.setMaxLength(32768)
        self.gsl_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_5.addWidget(self.gsl_input)


        self.horizontalLayout_5.addWidget(self.widget_6)

        self.widget_7 = QWidget(self.groupBox)
        self.widget_7.setObjectName(u"widget_7")
        self.verticalLayout_2 = QVBoxLayout(self.widget_7)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_2 = QLabel(self.widget_7)
        self.label_2.setObjectName(u"label_2")
        palette5 = QPalette()
        palette5.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette5.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette5.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette5.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette5.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette5.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette5.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette5.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette5.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette5.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette5.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_2.setPalette(palette5)
        self.label_2.setFont(font1)
        self.label_2.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_2.addWidget(self.label_2)

        self.label_3 = QLabel(self.widget_7)
        self.label_3.setObjectName(u"label_3")
        palette6 = QPalette()
        palette6.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette6.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette6.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette6.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette6.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette6.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette6.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette6.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette6.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette6.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette6.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_3.setPalette(palette6)
        self.label_3.setFont(font1)
        self.label_3.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_2.addWidget(self.label_3)

        self.label_4 = QLabel(self.widget_7)
        self.label_4.setObjectName(u"label_4")
        palette7 = QPalette()
        palette7.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette7.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette7.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette7.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette7.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette7.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette7.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette7.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette7.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette7.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette7.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_4.setPalette(palette7)
        self.label_4.setFont(font1)
        self.label_4.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_2.addWidget(self.label_4)


        self.horizontalLayout_5.addWidget(self.widget_7)


        self.verticalLayout_4.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.widget_4)
        self.groupBox_2.setObjectName(u"groupBox_2")
        sizePolicy2.setHeightForWidth(self.groupBox_2.sizePolicy().hasHeightForWidth())
        self.groupBox_2.setSizePolicy(sizePolicy2)
        palette8 = QPalette()
        palette8.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette8.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox_2.setPalette(palette8)
        self.horizontalLayout_6 = QHBoxLayout(self.groupBox_2)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(-1, 2, -1, 2)
        self.widget_11 = QWidget(self.groupBox_2)
        self.widget_11.setObjectName(u"widget_11")
        self.verticalLayout_7 = QVBoxLayout(self.widget_11)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(-1, 2, -1, -1)
        self.label_7 = QLabel(self.widget_11)
        self.label_7.setObjectName(u"label_7")
        palette9 = QPalette()
        palette9.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette9.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_7.setPalette(palette9)
        self.label_7.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_7)

        self.cl_const_input = QLineEdit(self.widget_11)
        self.cl_const_input.setObjectName(u"cl_const_input")
        self.cl_const_input.setMinimumSize(QSize(0, 16))
        self.cl_const_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.cl_const_input.setMaxLength(32768)
        self.cl_const_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_7.addWidget(self.cl_const_input)

        self.label_8 = QLabel(self.widget_11)
        self.label_8.setObjectName(u"label_8")
        palette10 = QPalette()
        palette10.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette10.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_8.setPalette(palette10)
        self.label_8.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_8)

        self.c_const_input = QLineEdit(self.widget_11)
        self.c_const_input.setObjectName(u"c_const_input")
        self.c_const_input.setMinimumSize(QSize(0, 16))
        self.c_const_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.c_const_input.setMaxLength(32768)
        self.c_const_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_7.addWidget(self.c_const_input)

        self.label_9 = QLabel(self.widget_11)
        self.label_9.setObjectName(u"label_9")
        palette11 = QPalette()
        palette11.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette11.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_9.setPalette(palette11)
        self.label_9.setFont(font1)

        self.verticalLayout_7.addWidget(self.label_9)

        self.gamma_input = QLineEdit(self.widget_11)
        self.gamma_input.setObjectName(u"gamma_input")
        self.gamma_input.setMinimumSize(QSize(0, 16))
        self.gamma_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.gamma_input.setMaxLength(32768)
        self.gamma_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_7.addWidget(self.gamma_input)


        self.horizontalLayout_6.addWidget(self.widget_11)

        self.widget_10 = QWidget(self.groupBox_2)
        self.widget_10.setObjectName(u"widget_10")
        self.verticalLayout_6 = QVBoxLayout(self.widget_10)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.label_12 = QLabel(self.widget_10)
        self.label_12.setObjectName(u"label_12")
        palette12 = QPalette()
        palette12.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette12.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette12.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette12.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette12.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette12.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette12.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette12.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette12.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette12.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette12.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_12.setPalette(palette12)
        self.label_12.setFont(font1)
        self.label_12.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_6.addWidget(self.label_12)

        self.label_10 = QLabel(self.widget_10)
        self.label_10.setObjectName(u"label_10")
        palette13 = QPalette()
        palette13.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette13.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette13.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette13.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette13.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette13.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette13.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette13.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette13.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette13.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette13.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_10.setPalette(palette13)
        self.label_10.setFont(font1)
        self.label_10.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_6.addWidget(self.label_10)

        self.label_13 = QLabel(self.widget_10)
        self.label_13.setObjectName(u"label_13")
        palette14 = QPalette()
        palette14.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette14.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette14.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette14.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette14.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette14.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette14.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette14.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette14.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette14.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette14.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_13.setPalette(palette14)
        self.label_13.setFont(font1)
        self.label_13.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_6.addWidget(self.label_13)


        self.horizontalLayout_6.addWidget(self.widget_10)


        self.verticalLayout_4.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(self.widget_4)
        self.groupBox_3.setObjectName(u"groupBox_3")
        sizePolicy2.setHeightForWidth(self.groupBox_3.sizePolicy().hasHeightForWidth())
        self.groupBox_3.setSizePolicy(sizePolicy2)
        palette15 = QPalette()
        palette15.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette15.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox_3.setPalette(palette15)
        self.horizontalLayout_7 = QHBoxLayout(self.groupBox_3)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(-1, 2, 9, 5)
        self.widget_12 = QWidget(self.groupBox_3)
        self.widget_12.setObjectName(u"widget_12")
        sizePolicy2.setHeightForWidth(self.widget_12.sizePolicy().hasHeightForWidth())
        self.widget_12.setSizePolicy(sizePolicy2)
        self.verticalLayout_8 = QVBoxLayout(self.widget_12)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.verticalLayout_8.setContentsMargins(-1, 2, 9, 9)
        self.label_14 = QLabel(self.widget_12)
        self.label_14.setObjectName(u"label_14")
        palette16 = QPalette()
        palette16.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette16.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_14.setPalette(palette16)
        self.label_14.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_14)

        self.pulse_duration_input = QLineEdit(self.widget_12)
        self.pulse_duration_input.setObjectName(u"pulse_duration_input")
        self.pulse_duration_input.setMinimumSize(QSize(0, 16))
        self.pulse_duration_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.pulse_duration_input.setMaxLength(32768)
        self.pulse_duration_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_8.addWidget(self.pulse_duration_input)

        self.label_15 = QLabel(self.widget_12)
        self.label_15.setObjectName(u"label_15")
        palette17 = QPalette()
        palette17.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette17.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_15.setPalette(palette17)
        self.label_15.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_15)

        self.laser_energy_input = QLineEdit(self.widget_12)
        self.laser_energy_input.setObjectName(u"laser_energy_input")
        self.laser_energy_input.setMinimumSize(QSize(0, 16))
        self.laser_energy_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.laser_energy_input.setMaxLength(32768)
        self.laser_energy_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_8.addWidget(self.laser_energy_input)

        self.label_16 = QLabel(self.widget_12)
        self.label_16.setObjectName(u"label_16")
        palette18 = QPalette()
        palette18.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette18.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_16.setPalette(palette18)
        self.label_16.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_16)

        self.radius_input = QLineEdit(self.widget_12)
        self.radius_input.setObjectName(u"radius_input")
        self.radius_input.setMinimumSize(QSize(0, 16))
        self.radius_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.radius_input.setMaxLength(32768)
        self.radius_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_8.addWidget(self.radius_input)

        self.label_26 = QLabel(self.widget_12)
        self.label_26.setObjectName(u"label_26")
        palette19 = QPalette()
        palette19.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette19.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_26.setPalette(palette19)
        self.label_26.setFont(font1)

        self.verticalLayout_8.addWidget(self.label_26)

        self.depth_input = QLineEdit(self.widget_12)
        self.depth_input.setObjectName(u"depth_input")
        self.depth_input.setMinimumSize(QSize(0, 16))
        self.depth_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.depth_input.setMaxLength(32768)
        self.depth_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_8.addWidget(self.depth_input)

        self.verticalLayout_8.setStretch(1, 1)
        self.verticalLayout_8.setStretch(3, 1)
        self.verticalLayout_8.setStretch(5, 1)
        self.verticalLayout_8.setStretch(7, 1)

        self.horizontalLayout_7.addWidget(self.widget_12)

        self.widget_13 = QWidget(self.groupBox_3)
        self.widget_13.setObjectName(u"widget_13")
        self.verticalLayout_9 = QVBoxLayout(self.widget_13)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.label_17 = QLabel(self.widget_13)
        self.label_17.setObjectName(u"label_17")
        palette20 = QPalette()
        palette20.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette20.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette20.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette20.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette20.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette20.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette20.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette20.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette20.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette20.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette20.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_17.setPalette(palette20)
        self.label_17.setFont(font1)
        self.label_17.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_9.addWidget(self.label_17)

        self.label_18 = QLabel(self.widget_13)
        self.label_18.setObjectName(u"label_18")
        palette21 = QPalette()
        palette21.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette21.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette21.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette21.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette21.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette21.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette21.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette21.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette21.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette21.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette21.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_18.setPalette(palette21)
        self.label_18.setFont(font1)
        self.label_18.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_9.addWidget(self.label_18)

        self.label_19 = QLabel(self.widget_13)
        self.label_19.setObjectName(u"label_19")
        palette22 = QPalette()
        palette22.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette22.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette22.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette22.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette22.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette22.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette22.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette22.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette22.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette22.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette22.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_19.setPalette(palette22)
        self.label_19.setFont(font1)
        self.label_19.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_9.addWidget(self.label_19)

        self.label_27 = QLabel(self.widget_13)
        self.label_27.setObjectName(u"label_27")
        palette23 = QPalette()
        palette23.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Button, brush)
        palette23.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Text, brush1)
        palette23.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Base, brush)
        palette23.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.Window, brush)
        palette23.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Button, brush)
        palette23.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Text, brush1)
        palette23.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Base, brush)
        palette23.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.Window, brush)
        palette23.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Button, brush)
        palette23.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Base, brush)
        palette23.setBrush(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Window, brush)
        self.label_27.setPalette(palette23)
        self.label_27.setFont(font1)
        self.label_27.setTextFormat(Qt.TextFormat.AutoText)

        self.verticalLayout_9.addWidget(self.label_27)


        self.horizontalLayout_7.addWidget(self.widget_13)


        self.verticalLayout_4.addWidget(self.groupBox_3)

        self.groupBox_4 = QGroupBox(self.widget_4)
        self.groupBox_4.setObjectName(u"groupBox_4")
        sizePolicy2.setHeightForWidth(self.groupBox_4.sizePolicy().hasHeightForWidth())
        self.groupBox_4.setSizePolicy(sizePolicy2)
        palette24 = QPalette()
        palette24.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette24.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.groupBox_4.setPalette(palette24)
        self.horizontalLayout_8 = QHBoxLayout(self.groupBox_4)
        self.horizontalLayout_8.setSpacing(6)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(-1, 2, -1, 2)
        self.widget_14 = QWidget(self.groupBox_4)
        self.widget_14.setObjectName(u"widget_14")
        self.verticalLayout_10 = QVBoxLayout(self.widget_14)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(-1, -1, 30, -1)
        self.label_20 = QLabel(self.widget_14)
        self.label_20.setObjectName(u"label_20")
        palette25 = QPalette()
        palette25.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette25.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_20.setPalette(palette25)
        self.label_20.setFont(font1)

        self.verticalLayout_10.addWidget(self.label_20)

        self.h_input = QLineEdit(self.widget_14)
        self.h_input.setObjectName(u"h_input")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.h_input.sizePolicy().hasHeightForWidth())
        self.h_input.setSizePolicy(sizePolicy3)
        self.h_input.setMinimumSize(QSize(0, 16))
        self.h_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.h_input.setMaxLength(32768)
        self.h_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_10.addWidget(self.h_input)

        self.label_21 = QLabel(self.widget_14)
        self.label_21.setObjectName(u"label_21")
        palette26 = QPalette()
        palette26.setBrush(QPalette.ColorGroup.Active, QPalette.ColorRole.WindowText, brush1)
        palette26.setBrush(QPalette.ColorGroup.Inactive, QPalette.ColorRole.WindowText, brush1)
        self.label_21.setPalette(palette26)
        self.label_21.setFont(font1)

        self.verticalLayout_10.addWidget(self.label_21)

        self.n_input = QLineEdit(self.widget_14)
        self.n_input.setObjectName(u"n_input")
        self.n_input.setMinimumSize(QSize(0, 16))
        self.n_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.n_input.setMaxLength(32768)
        self.n_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_10.addWidget(self.n_input)

        self.label_22 = QLabel(self.widget_14)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setFont(font1)

        self.verticalLayout_10.addWidget(self.label_22)

        self.measure_time_input = QLineEdit(self.widget_14)
        self.measure_time_input.setObjectName(u"measure_time_input")
        self.measure_time_input.setMinimumSize(QSize(0, 16))
        self.measure_time_input.setStyleSheet(u"QLineEdit {\n"
"border: 1px solid black;\n"
"border-radius: 8px;\n"
"background:rgb(190, 190, 190) ;\n"
"}\n"
"QLineEdit::focus{\n"
"border: 2px solid orange;\n"
"border-color: orange;\n"
"}")
        self.measure_time_input.setMaxLength(32768)
        self.measure_time_input.setAlignment(Qt.AlignmentFlag.AlignLeading|Qt.AlignmentFlag.AlignLeft|Qt.AlignmentFlag.AlignVCenter)

        self.verticalLayout_10.addWidget(self.measure_time_input)


        self.horizontalLayout_8.addWidget(self.widget_14)

        self.widget_15 = QWidget(self.groupBox_4)
        self.widget_15.setObjectName(u"widget_15")
        self.verticalLayout_11 = QVBoxLayout(self.widget_15)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")

        self.horizontalLayout_8.addWidget(self.widget_15)


        self.verticalLayout_4.addWidget(self.groupBox_4)

        self.verticalLayout_4.setStretch(0, 4)
        self.verticalLayout_4.setStretch(1, 4)
        self.verticalLayout_4.setStretch(2, 5)
        self.verticalLayout_4.setStretch(3, 4)

        self.horizontalLayout_2.addWidget(self.widget_4)

        self.widget_5 = QWidget(self.widget)
        self.widget_5.setObjectName(u"widget_5")
        self.verticalLayout_3 = QVBoxLayout(self.widget_5)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.widget_8 = QWidget(self.widget_5)
        self.widget_8.setObjectName(u"widget_8")
        self.graph = QWidget(self.widget_8)
        self.graph.setObjectName(u"graph")
        self.graph.setGeometry(QRect(230, 10, 620, 450))
        sizePolicy1.setHeightForWidth(self.graph.sizePolicy().hasHeightForWidth())
        self.graph.setSizePolicy(sizePolicy1)
        self.graph.setMinimumSize(QSize(0, 0))
        font2 = QFont()
        font2.setPointSize(12)
        self.graph.setFont(font2)

        self.verticalLayout_3.addWidget(self.widget_8)

        self.widget_9 = QWidget(self.widget_5)
        self.widget_9.setObjectName(u"widget_9")
        sizePolicy1.setHeightForWidth(self.widget_9.sizePolicy().hasHeightForWidth())
        self.widget_9.setSizePolicy(sizePolicy1)
        self.horizontalLayout_4 = QHBoxLayout(self.widget_9)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(-1, -1, -1, 2)
        self.widget_e = QWidget(self.widget_9)
        self.widget_e.setObjectName(u"widget_e")

        self.horizontalLayout_4.addWidget(self.widget_e)

        self.widget_s = QWidget(self.widget_9)
        self.widget_s.setObjectName(u"widget_s")

        self.horizontalLayout_4.addWidget(self.widget_s)

        self.widget_l = QWidget(self.widget_9)
        self.widget_l.setObjectName(u"widget_l")

        self.horizontalLayout_4.addWidget(self.widget_l)

        self.horizontalLayout_4.setStretch(0, 1)
        self.horizontalLayout_4.setStretch(1, 1)
        self.horizontalLayout_4.setStretch(2, 1)

        self.verticalLayout_3.addWidget(self.widget_9)

        self.verticalLayout_3.setStretch(0, 5)
        self.verticalLayout_3.setStretch(1, 4)

        self.horizontalLayout_2.addWidget(self.widget_5)

        self.horizontalLayout_2.setStretch(0, 1)
        self.horizontalLayout_2.setStretch(1, 5)

        self.verticalLayout.addWidget(self.widget)

        self.widget_3 = QWidget(self.centralwidget)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(0, 10))
        self.widget_3.setFont(font)
        self.horizontalLayout_3 = QHBoxLayout(self.widget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_11 = QLabel(self.widget_3)
        self.label_11.setObjectName(u"label_11")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Minimum)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.label_11.sizePolicy().hasHeightForWidth())
        self.label_11.setSizePolicy(sizePolicy4)
        font3 = QFont()
        font3.setPointSize(8)
        self.label_11.setFont(font3)
        self.label_11.setStyleSheet(u"QLabel{\n"
"color: rgb(250, 138, 0)\n"
"}")

        self.horizontalLayout_3.addWidget(self.label_11)


        self.verticalLayout.addWidget(self.widget_3)

        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        sizePolicy5 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.MinimumExpanding)
        sizePolicy5.setHorizontalStretch(0)
        sizePolicy5.setVerticalStretch(0)
        sizePolicy5.setHeightForWidth(self.widget_2.sizePolicy().hasHeightForWidth())
        self.widget_2.setSizePolicy(sizePolicy5)
        self.widget_2.setMinimumSize(QSize(0, 50))
        self.horizontalLayout = QHBoxLayout(self.widget_2)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.set_nickel_button = QPushButton(self.widget_2)
        self.set_nickel_button.setObjectName(u"set_nickel_button")
        self.set_nickel_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_nickel_button)

        self.set_cobalt_button = QPushButton(self.widget_2)
        self.set_cobalt_button.setObjectName(u"set_cobalt_button")
        self.set_cobalt_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_cobalt_button)

        self.set_gadolin_button = QPushButton(self.widget_2)
        self.set_gadolin_button.setObjectName(u"set_gadolin_button")
        self.set_gadolin_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.set_gadolin_button)

        self.horizontalSpacer = QSpacerItem(500, 20, QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.back_button = QPushButton(self.widget_2)
        self.back_button.setObjectName(u"back_button")
        self.back_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.back_button)

        self.reset_button = QPushButton(self.widget_2)
        self.reset_button.setObjectName(u"reset_button")
        self.reset_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.reset_button)

        self.simulate_button = QPushButton(self.widget_2)
        self.simulate_button.setObjectName(u"simulate_button")
        self.simulate_button.setStyleSheet(u"QPushButton {\n"
"border: 1px solid black;\n"
"background: rgb(250, 138, 0);\n"
"}")

        self.horizontalLayout.addWidget(self.simulate_button)


        self.verticalLayout.addWidget(self.widget_2)

        self.verticalLayout.setStretch(0, 1)
        Window1.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Window1)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1410, 26))
        Window1.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Window1)
        self.statusbar.setObjectName(u"statusbar")
        Window1.setStatusBar(self.statusbar)

        self.retranslateUi(Window1)

        QMetaObject.connectSlotsByName(Window1)
    # setupUi

    def retranslateUi(self, Window1):
        Window1.setWindowTitle(QCoreApplication.translate("Window1", u"MainWindow", None))
        self.groupBox.setTitle(QCoreApplication.translate("Window1", u"Wsp\u00f3\u0142czynniki wymiany energii", None))
        self.label.setText(QCoreApplication.translate("Window1", u"Elektron-sie\u0107", None))
        self.label_5.setText(QCoreApplication.translate("Window1", u"Elektron-spin", None))
        self.label_6.setText(QCoreApplication.translate("Window1", u"Spin-sie\u0107", None))
        self.label_2.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">W m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-1</span></p></body></html>", None))
        self.label_3.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">W m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-1</span></p></body></html>", None))
        self.label_4.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">W m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-1</span></p></body></html>", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Window1", u"Pojemno\u015bci cieplne", None))
        self.label_7.setText(QCoreApplication.translate("Window1", u"Sie\u0107", None))
        self.label_8.setText(QCoreApplication.translate("Window1", u"Ca\u0142y uk\u0142ad", None))
        self.label_9.setText(QCoreApplication.translate("Window1", u"Wsp\u00f3\u0142czynnik gamma", None))
        self.label_12.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">J m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-1</span></p></body></html>", None))
        self.label_10.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">J m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-1</span></p></body></html>", None))
        self.label_13.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">J m </span><span style=\" color:#fa8a00; vertical-align:super;\">-3</span><span style=\" color:#fa8a00;\"> K </span><span style=\" color:#fa8a00; vertical-align:super;\">-2</span></p></body></html>", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Window1", u"Parametry lasera", None))
        self.label_14.setText(QCoreApplication.translate("Window1", u"Czas trwania", None))
        self.label_15.setText(QCoreApplication.translate("Window1", u"G\u0119sto\u015b\u0107 energii", None))
        self.label_16.setText(QCoreApplication.translate("Window1", u"Promie\u0144", None))
        self.label_26.setText(QCoreApplication.translate("Window1", u"G\u0142\u0119boko\u015b\u0107 padania", None))
        self.label_17.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">fs</span></p></body></html>", None))
        self.label_18.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">J m </span><span style=\" color:#fa8a00; vertical-align:super;\">-2</span></p></body></html>", None))
        self.label_19.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">\u00b5m</span></p></body></html>", None))
        self.label_27.setText(QCoreApplication.translate("Window1", u"<html><head/><body><p><span style=\" color:#fa8a00;\">nm</span></p></body></html>", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("Window1", u"Parametry symulacji", None))
        self.label_20.setText(QCoreApplication.translate("Window1", u"Krok czasowy", None))
        self.label_21.setText(QCoreApplication.translate("Window1", u"Liczba krok\u00f3w", None))
        self.label_22.setText(QCoreApplication.translate("Window1", u"Czas pomiaru (numer kroku)", None))
        self.label_11.setText(QCoreApplication.translate("Window1", u"Wpisz domy\u015blne warto\u015bci", None))
        self.set_nickel_button.setText(QCoreApplication.translate("Window1", u"Nikiel", None))
        self.set_cobalt_button.setText(QCoreApplication.translate("Window1", u"Kobalt", None))
        self.set_gadolin_button.setText(QCoreApplication.translate("Window1", u"Gadolin", None))
        self.back_button.setText(QCoreApplication.translate("Window1", u"Powr\u00f3t", None))
        self.reset_button.setText(QCoreApplication.translate("Window1", u"Reset danych", None))
        self.simulate_button.setText(QCoreApplication.translate("Window1", u"Symuluj", None))
    # retranslateUi

