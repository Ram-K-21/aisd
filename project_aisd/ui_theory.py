# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'theory.ui'
##
## Created by: Qt User Interface Compiler version 6.7.0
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QMenuBar, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStatusBar, QTextEdit,
    QVBoxLayout, QWidget)

class Ui_Theory(object):
    def setupUi(self, Theory):
        if not Theory.objectName():
            Theory.setObjectName(u"Theory")
        Theory.resize(1440, 951)
        Theory.setMinimumSize(QSize(700, 700))
        Theory.setStyleSheet(u"background-color: rgb(2, 49, 93);\n"
"color: rgb(255, 255, 255);\n"
"font: 10pt \"URW Gothic\";")
        self.centralwidget = QWidget(Theory)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_2 = QFrame(self.centralwidget)
        self.frame_2.setObjectName(u"frame_2")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame_2.sizePolicy().hasHeightForWidth())
        self.frame_2.setSizePolicy(sizePolicy)
        self.frame_2.setMinimumSize(QSize(0, 0))
        self.frame_2.setMaximumSize(QSize(16777215, 16777215))
        self.frame_2.setStyleSheet(u"border: 0px;")
        self.frame_2.setFrameShape(QFrame.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_2)
        self.horizontalLayout.setSpacing(10)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(20, 6, 20, 7)
        self.test_info = QLabel(self.frame_2)
        self.test_info.setObjectName(u"test_info")
        sizePolicy.setHeightForWidth(self.test_info.sizePolicy().hasHeightForWidth())
        self.test_info.setSizePolicy(sizePolicy)
        self.test_info.setMinimumSize(QSize(0, 40))
        self.test_info.setMaximumSize(QSize(16777215, 40))
        self.test_info.setStyleSheet(u"border: 0px;\n"
"background-color: rgb(91, 160, 191);\n"
"border-radius: 10;\n"
"font-size: 12pt;\n"
"padding: 5px 10px 5px 10px;")

        self.horizontalLayout.addWidget(self.test_info)

        self.horizontalSpacer = QSpacerItem(1137, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)

        self.photo = QLabel(self.frame_2)
        self.photo.setObjectName(u"photo")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.photo.sizePolicy().hasHeightForWidth())
        self.photo.setSizePolicy(sizePolicy1)
        self.photo.setMinimumSize(QSize(46, 61))
        self.photo.setMaximumSize(QSize(46, 61))
        self.photo.setStyleSheet(u"background-image: url(:/test_img/user_50.png);\n"
"background-repeat: none;")

        self.horizontalLayout.addWidget(self.photo)


        self.verticalLayout.addWidget(self.frame_2)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setMinimumSize(QSize(0, 3))
        self.line.setMaximumSize(QSize(16777215, 3))
        self.line.setStyleSheet(u"background-color: rgb(227, 134, 100);")
        self.line.setLineWidth(0)
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line)

        self.frame = QFrame(self.centralwidget)
        self.frame.setObjectName(u"frame")
        self.frame.setStyleSheet(u"border: none;")
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.frame_5 = QFrame(self.frame)
        self.frame_5.setObjectName(u"frame_5")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.frame_5.sizePolicy().hasHeightForWidth())
        self.frame_5.setSizePolicy(sizePolicy2)
        self.frame_5.setMinimumSize(QSize(700, 500))
        self.frame_5.setMaximumSize(QSize(900, 500))
        self.frame_5.setBaseSize(QSize(0, 0))
        self.frame_5.setStyleSheet(u"border: 3px solid #E38664;\n"
"border-radius: 40;")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_5)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(20, 20, 20, 20)
        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.scroll_area = QScrollArea(self.frame_5)
        self.scroll_area.setObjectName(u"scroll_area")
        self.scroll_area.setStyleSheet(u"QScrollBar{width: 0px; height: 0px;}\n"
"QScrollArea{border: 0px;}\n"
"QWidget{border: 0px;}")
        self.scroll_area.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 852, 418))
        self.verticalLayout_5 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_5.setSpacing(0)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.verticalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.theory = QTextEdit(self.scrollAreaWidgetContents_3)
        self.theory.setObjectName(u"theory")
        font = QFont()
        font.setFamilies([u"URW Gothic"])
        font.setPointSize(12)
        font.setBold(False)
        font.setItalic(False)
        self.theory.setFont(font)
        self.theory.setStyleSheet(u"background-color: rgb(2, 49, 93);\n"
"font-size: 12pt;")
        self.theory.setReadOnly(True)

        self.verticalLayout_5.addWidget(self.theory)

        self.scroll_area.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_3.addWidget(self.scroll_area)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_2)

        self.read = QPushButton(self.frame_5)
        self.read.setObjectName(u"read")
        self.read.setStyleSheet(u"QPushButton{\n"
"font-size: 15pt;\n"
"background-color: rgb(255, 165, 102);\n"
"border-radius: 10;\n"
"padding: 2px 10px 4px 10px;\n"
"border: none;\n"
"}\n"
"QPushButton:pressed{\n"
"color: #FFFFFF; \n"
"background-color: #FF8936;\n"
"border-radius: 10;\n"
"padding: 2px 10px 4px 10px;\n"
"border: none;\n"
"}\n"
"QPushButton:disabled{\n"
"color: #FFFFFF;\n"
"background-color: #FFC094;\n"
"border-radius: 10;\n"
"padding: 2px 10px 4px 10px;\n"
"border: none;\n"
"}")

        self.horizontalLayout_3.addWidget(self.read)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)


        self.verticalLayout_2.addLayout(self.verticalLayout_3)


        self.horizontalLayout_4.addWidget(self.frame_5)


        self.verticalLayout.addWidget(self.frame)

        Theory.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(Theory)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1440, 22))
        Theory.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(Theory)
        self.statusbar.setObjectName(u"statusbar")
        Theory.setStatusBar(self.statusbar)

        self.retranslateUi(Theory)

        QMetaObject.connectSlotsByName(Theory)
    # setupUi

    def retranslateUi(self, Theory):
        Theory.setWindowTitle(QCoreApplication.translate("Theory", u"Test", None))
        self.test_info.setText("")
        self.photo.setText("")
        self.read.setText(QCoreApplication.translate("Theory", u"\u041f\u0440\u043e\u0447\u0438\u0442\u0430\u043d\u043e", None))
    # retranslateUi

