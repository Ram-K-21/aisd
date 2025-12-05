# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'load_user.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPushButton, QScrollArea, QSizePolicy,
    QSpacerItem, QStatusBar, QVBoxLayout, QWidget)
import res_rc

class Ui_LoadUser(object):
    def setupUi(self, LoadUser):
        if not LoadUser.objectName():
            LoadUser.setObjectName(u"LoadUser")
        LoadUser.resize(1440, 700)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(LoadUser.sizePolicy().hasHeightForWidth())
        LoadUser.setSizePolicy(sizePolicy)
        LoadUser.setMinimumSize(QSize(700, 700))
        LoadUser.setStyleSheet(u"background-color: #19493F;\n"
"color: #ffffff;\n"
"font: 10pt \"URW Gothic\";")
        self.centralwidget = QWidget(LoadUser)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"color:rgb(255, 255, 255);")
        self.gridLayout = QGridLayout(self.centralwidget)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_5 = QFrame(self.centralwidget)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setStyleSheet(u"border: 0px;")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.frame_5.setLineWidth(0)
        self.verticalLayout_3 = QVBoxLayout(self.frame_5)
        self.verticalLayout_3.setSpacing(30)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(40, 30, 200, 10)
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.title = QLabel(self.frame_5)
        self.title.setObjectName(u"title")
        self.title.setMaximumSize(QSize(16777215, 30))
        font = QFont()
        font.setFamilies([u"URW Gothic"])
        font.setBold(False)
        font.setItalic(False)
        self.title.setFont(font)
        self.title.setStyleSheet(u"font-size: 30px;\n"
"")
        self.title.setMargin(0)
        self.title.setIndent(-3)

        self.horizontalLayout_2.addWidget(self.title)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_2)

        self.scrollArea = QScrollArea(self.frame_5)
        self.scrollArea.setObjectName(u"scrollArea")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.scrollArea.sizePolicy().hasHeightForWidth())
        self.scrollArea.setSizePolicy(sizePolicy1)
        self.scrollArea.setStyleSheet(u"QScrollBar:vertical{\n"
"width: 5px;\n"
"border: none;\n"
"background-color: #8FE8CA;\n"
"border-radius: 0;\n"
"}\n"
"QScrollBar::handle:vertical{\n"
"width: 3px;\n"
"border: none;\n"
"background-color: #197664;\n"
"border-radius: 2;\n"
"}\n"
"QScrollBar::sub-line:vertical{\n"
"width: 0px;\n"
"height: 0px;\n"
"border: none;\n"
"}\n"
"QScrollBar::add-line:vertical{\n"
"width: 0px;\n"
"height: 0px;\n"
"border: none;\n"
"}\n"
"QScrollArea{font: 18px \"URW Gothic\";}\n"
"QWidget{font: 18px \"URW Gothic\";}")
        self.scrollArea.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 840, 477))
        self.horizontalLayout_8 = QHBoxLayout(self.scrollAreaWidgetContents_3)
        self.horizontalLayout_8.setSpacing(200)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setHorizontalSpacing(10)
        self.gridLayout_2.setVerticalSpacing(0)
        self.label_5 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setMaximumSize(QSize(16777215, 30))
        self.label_5.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_5, 7, 0, 1, 1)

        self.lineEdit_5 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_5.setObjectName(u"lineEdit_5")
        self.lineEdit_5.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_5, 4, 2, 1, 1)

        self.lineEdit_4 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_4.setObjectName(u"lineEdit_4")
        self.lineEdit_4.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_4, 3, 2, 1, 1)

        self.label = QLabel(self.scrollAreaWidgetContents_3)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(16777215, 30))
        self.label.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label, 4, 0, 1, 1)

        self.label_3 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setMaximumSize(QSize(16777215, 30))
        self.label_3.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_3, 0, 0, 1, 1)

        self.label_6 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setMaximumSize(QSize(16777215, 30))
        self.label_6.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_6, 1, 0, 1, 1)

        self.lineEdit_3 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_3.setObjectName(u"lineEdit_3")
        self.lineEdit_3.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_3, 2, 2, 1, 1)

        self.lineEdit_7 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_7.setObjectName(u"lineEdit_7")
        self.lineEdit_7.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_7, 6, 2, 1, 1)

        self.label_8 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setMaximumSize(QSize(16777215, 30))
        self.label_8.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_8, 3, 0, 1, 1)

        self.lineEdit_6 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_6.setObjectName(u"lineEdit_6")
        self.lineEdit_6.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_6, 5, 2, 1, 1)

        self.label_4 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setMaximumSize(QSize(16777215, 30))
        self.label_4.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_4, 6, 0, 1, 1)

        self.label_7 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setMaximumSize(QSize(16777215, 30))
        self.label_7.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_7, 2, 0, 1, 1)

        self.lineEdit_2 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_2.setObjectName(u"lineEdit_2")
        self.lineEdit_2.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_2, 1, 2, 1, 1)

        self.label_2 = QLabel(self.scrollAreaWidgetContents_3)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setMaximumSize(QSize(16777215, 30))
        self.label_2.setStyleSheet(u"font-size: 18px;")

        self.gridLayout_2.addWidget(self.label_2, 5, 0, 1, 1)

        self.lineEdit = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit, 0, 2, 1, 1)

        self.lineEdit_8 = QLineEdit(self.scrollAreaWidgetContents_3)
        self.lineEdit_8.setObjectName(u"lineEdit_8")
        self.lineEdit_8.setStyleSheet(u"padding: 0px 0px 0px 5px;\n"
"border: 2px solid #9DA2B0;\n"
"border-radius: 10;\n"
"font-size: 18px;\n"
"color: #D1D1D1;")

        self.gridLayout_2.addWidget(self.lineEdit_8, 7, 2, 1, 1)


        self.horizontalLayout_8.addLayout(self.gridLayout_2)

        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setSpacing(30)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.lk_photo = QLabel(self.scrollAreaWidgetContents_3)
        self.lk_photo.setObjectName(u"lk_photo")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.lk_photo.sizePolicy().hasHeightForWidth())
        self.lk_photo.setSizePolicy(sizePolicy2)
        self.lk_photo.setMinimumSize(QSize(150, 200))
        self.lk_photo.setMaximumSize(QSize(150, 200))
        self.lk_photo.setStyleSheet(u"background-image: url(:/load_user_img/user_150.png);\n"
"background-repeat: none;")

        self.verticalLayout_4.addWidget(self.lk_photo, 0, Qt.AlignHCenter)

        self.pushButton_2 = QPushButton(self.scrollAreaWidgetContents_3)
        self.pushButton_2.setObjectName(u"pushButton_2")
        self.pushButton_2.setMinimumSize(QSize(0, 30))
        self.pushButton_2.setStyleSheet(u"background: #FEA465;\n"
"border-radius: 8;\n"
"font-size: 18px;\n"
"padding: 3px 20px 4px 20px;\n"
"")

        self.verticalLayout_4.addWidget(self.pushButton_2)

        self.verticalSpacer_2 = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_4.addItem(self.verticalSpacer_2)


        self.horizontalLayout_8.addLayout(self.verticalLayout_4)

        self.scrollArea.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_3.addWidget(self.scrollArea)


        self.gridLayout.addWidget(self.frame_5, 2, 1, 1, 1)

        self.frame_4 = QFrame(self.centralwidget)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"border: 0px;")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 6, 20, 7)
        self.horizontalSpacer = QSpacerItem(1007, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_7.addItem(self.horizontalSpacer)

        self.photo = QLabel(self.frame_4)
        self.photo.setObjectName(u"photo")
        sizePolicy2.setHeightForWidth(self.photo.sizePolicy().hasHeightForWidth())
        self.photo.setSizePolicy(sizePolicy2)
        self.photo.setMinimumSize(QSize(46, 61))
        self.photo.setMaximumSize(QSize(46, 61))
        self.photo.setStyleSheet(u"background-image: url(:/load_user_img/user_50.png);\n"
"background-repeat: none;")

        self.horizontalLayout_7.addWidget(self.photo)


        self.gridLayout.addWidget(self.frame_4, 0, 1, 1, 1)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        sizePolicy.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
        self.groupBox.setSizePolicy(sizePolicy)
        self.groupBox.setMinimumSize(QSize(0, 0))
        self.groupBox.setMaximumSize(QSize(360, 16777215))
        self.groupBox.setStyleSheet(u"border: 0px;\n"
"background-color: #197664;\n"
"font: 10pt \"URW Gothic\";")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.groupBox)
        self.frame.setObjectName(u"frame")
        self.frame.setMinimumSize(QSize(0, 0))
        self.frame.setMaximumSize(QSize(16777215, 16777215))
        self.frame.setFrameShape(QFrame.StyledPanel)
        self.frame.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame)
        self.horizontalLayout_9.setSpacing(0)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(20, 12, 0, 12)
        self.menu_button = QPushButton(self.frame)
        self.menu_button.setObjectName(u"menu_button")
        self.menu_button.setMinimumSize(QSize(50, 50))
        self.menu_button.setMaximumSize(QSize(50, 50))
        self.menu_button.setStyleSheet(u"background-image: url(:/load_user_img/menu.png);\n"
"border: 0px;\n"
"border-radius: 25;")
        self.menu_button.setIconSize(QSize(50, 50))

        self.horizontalLayout_9.addWidget(self.menu_button)

        self.horizontalSpacer_8 = QSpacerItem(288, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_8)


        self.verticalLayout_2.addWidget(self.frame)

        self.line_3 = QFrame(self.groupBox)
        self.line_3.setObjectName(u"line_3")
        self.line_3.setStyleSheet(u"background-color: rgb(227, 134, 100);")
        self.line_3.setLineWidth(0)
        self.line_3.setFrameShape(QFrame.Shape.HLine)
        self.line_3.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout_2.addWidget(self.line_3)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.frame_3 = QFrame(self.groupBox)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setMinimumSize(QSize(0, 47))
        self.frame_3.setMaximumSize(QSize(16777215, 47))
        self.frame_3.setFrameShape(QFrame.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Raised)

        self.verticalLayout.addWidget(self.frame_3)

        self.load_test = QFrame(self.groupBox)
        self.load_test.setObjectName(u"load_test")
        self.load_test.setMinimumSize(QSize(0, 60))
        self.load_test.setMaximumSize(QSize(16777215, 60))
        self.load_test.setFrameShape(QFrame.StyledPanel)
        self.load_test.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.load_test)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(20, 0, 0, 0)
        self.load_test_button = QPushButton(self.load_test)
        self.load_test_button.setObjectName(u"load_test_button")
        sizePolicy.setHeightForWidth(self.load_test_button.sizePolicy().hasHeightForWidth())
        self.load_test_button.setSizePolicy(sizePolicy)
        self.load_test_button.setMinimumSize(QSize(0, 60))
        self.load_test_button.setMaximumSize(QSize(16777215, 70))
        font1 = QFont()
        font1.setFamilies([u"URW Gothic"])
        font1.setPointSize(14)
        font1.setBold(False)
        font1.setItalic(False)
        self.load_test_button.setFont(font1)
        self.load_test_button.setStyleSheet(u"font-size: 14pt;\n"
"color: #ffffff;")
        self.load_test_button.setFlat(True)

        self.horizontalLayout_4.addWidget(self.load_test_button)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_5)


        self.verticalLayout.addWidget(self.load_test)

        self.line_4 = QFrame(self.groupBox)
        self.line_4.setObjectName(u"line_4")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.line_4.sizePolicy().hasHeightForWidth())
        self.line_4.setSizePolicy(sizePolicy3)
        self.line_4.setMinimumSize(QSize(0, 2))
        self.line_4.setMaximumSize(QSize(400, 2))
        self.line_4.setStyleSheet(u"background-color: #8FE8CA;")
        self.line_4.setFrameShape(QFrame.Shape.HLine)
        self.line_4.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_4)

        self.results = QFrame(self.groupBox)
        self.results.setObjectName(u"results")
        self.results.setMinimumSize(QSize(0, 60))
        self.results.setMaximumSize(QSize(16777215, 60))
        self.results.setFrameShape(QFrame.StyledPanel)
        self.results.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.results)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(20, 0, 0, 0)
        self.results_button = QPushButton(self.results)
        self.results_button.setObjectName(u"results_button")
        self.results_button.setMinimumSize(QSize(0, 60))
        self.results_button.setMaximumSize(QSize(16777215, 70))
        self.results_button.setStyleSheet(u"font-size: 14pt;\n"
"color: #ffffff;")

        self.horizontalLayout_3.addWidget(self.results_button)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer_3)


        self.verticalLayout.addWidget(self.results)

        self.line_2 = QFrame(self.groupBox)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setMinimumSize(QSize(0, 2))
        self.line_2.setMaximumSize(QSize(400, 2))
        self.line_2.setStyleSheet(u"background-color: #8FE8CA;")
        self.line_2.setLineWidth(0)
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_2)

        self.users = QFrame(self.groupBox)
        self.users.setObjectName(u"users")
        self.users.setMinimumSize(QSize(0, 60))
        self.users.setMaximumSize(QSize(16777215, 60))
        self.users.setFrameShape(QFrame.StyledPanel)
        self.users.setFrameShadow(QFrame.Raised)
        self.horizontalLayout = QHBoxLayout(self.users)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(20, 0, 0, 0)
        self.users_button = QPushButton(self.users)
        self.users_button.setObjectName(u"users_button")
        sizePolicy.setHeightForWidth(self.users_button.sizePolicy().hasHeightForWidth())
        self.users_button.setSizePolicy(sizePolicy)
        self.users_button.setMinimumSize(QSize(0, 60))
        self.users_button.setMaximumSize(QSize(16777215, 70))
        self.users_button.setStyleSheet(u"font-size: 14pt;\n"
"color: #ffffff;")
        self.users_button.setFlat(True)

        self.horizontalLayout.addWidget(self.users_button)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_4)

        self.arrow_button = QPushButton(self.users)
        self.arrow_button.setObjectName(u"arrow_button")
        sizePolicy.setHeightForWidth(self.arrow_button.sizePolicy().hasHeightForWidth())
        self.arrow_button.setSizePolicy(sizePolicy)
        self.arrow_button.setMinimumSize(QSize(60, 0))
        self.arrow_button.setMaximumSize(QSize(60, 16777215))
        self.arrow_button.setStyleSheet(u"t")
        icon = QIcon()
        icon.addFile(u":/load_user_img/arrow(g).png", QSize(), QIcon.Normal, QIcon.Off)
        self.arrow_button.setIcon(icon)
        self.arrow_button.setIconSize(QSize(18, 18))
        self.arrow_button.setFlat(True)

        self.horizontalLayout.addWidget(self.arrow_button)


        self.verticalLayout.addWidget(self.users)

        self.line_5 = QFrame(self.groupBox)
        self.line_5.setObjectName(u"line_5")
        sizePolicy3.setHeightForWidth(self.line_5.sizePolicy().hasHeightForWidth())
        self.line_5.setSizePolicy(sizePolicy3)
        self.line_5.setMinimumSize(QSize(0, 2))
        self.line_5.setMaximumSize(QSize(400, 2))
        self.line_5.setStyleSheet(u"background-color: #8FE8CA;")
        self.line_5.setFrameShape(QFrame.Shape.HLine)
        self.line_5.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_5)

        self.load_user = QFrame(self.groupBox)
        self.load_user.setObjectName(u"load_user")
        self.load_user.setMinimumSize(QSize(0, 60))
        self.load_user.setMaximumSize(QSize(16777215, 60))
        self.load_user.setStyleSheet(u"background-color: #19493F;")
        self.load_user.setFrameShape(QFrame.StyledPanel)
        self.load_user.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.load_user)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(30, 0, 0, 0)
        self.load_user_d_arrow = QPushButton(self.load_user)
        self.load_user_d_arrow.setObjectName(u"load_user_d_arrow")
        sizePolicy.setHeightForWidth(self.load_user_d_arrow.sizePolicy().hasHeightForWidth())
        self.load_user_d_arrow.setSizePolicy(sizePolicy)
        self.load_user_d_arrow.setMinimumSize(QSize(23, 0))
        self.load_user_d_arrow.setMaximumSize(QSize(23, 60))
        self.load_user_d_arrow.setStyleSheet(u"background-color: #19493F;\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/load_user_img/double_arrow(g).png", QSize(), QIcon.Normal, QIcon.Off)
        self.load_user_d_arrow.setIcon(icon1)
        self.load_user_d_arrow.setIconSize(QSize(23, 18))
        self.load_user_d_arrow.setFlat(True)

        self.horizontalLayout_5.addWidget(self.load_user_d_arrow)

        self.load_user_button = QPushButton(self.load_user)
        self.load_user_button.setObjectName(u"load_user_button")
        sizePolicy.setHeightForWidth(self.load_user_button.sizePolicy().hasHeightForWidth())
        self.load_user_button.setSizePolicy(sizePolicy)
        self.load_user_button.setMinimumSize(QSize(60, 0))
        self.load_user_button.setMaximumSize(QSize(16777215, 60))
        self.load_user_button.setStyleSheet(u"background-color: #19493F;\n"
"font-size: 14pt;\n"
"color: #ffffff;\n"
"padding: 0px 10px 0px 10px;")
        self.load_user_button.setFlat(True)

        self.horizontalLayout_5.addWidget(self.load_user_button)

        self.horizontalSpacer_6 = QSpacerItem(40, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_6)


        self.verticalLayout.addWidget(self.load_user)

        self.line_7 = QFrame(self.groupBox)
        self.line_7.setObjectName(u"line_7")
        sizePolicy3.setHeightForWidth(self.line_7.sizePolicy().hasHeightForWidth())
        self.line_7.setSizePolicy(sizePolicy3)
        self.line_7.setMinimumSize(QSize(0, 2))
        self.line_7.setMaximumSize(QSize(16777215, 2))
        self.line_7.setStyleSheet(u"background-color: #8FE8CA;")
        self.line_7.setFrameShape(QFrame.Shape.HLine)
        self.line_7.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_7)

        self.edit_user = QFrame(self.groupBox)
        self.edit_user.setObjectName(u"edit_user")
        self.edit_user.setMinimumSize(QSize(0, 60))
        self.edit_user.setMaximumSize(QSize(16777215, 60))
        self.edit_user.setStyleSheet(u"background-color: #19493F;")
        self.edit_user.setFrameShape(QFrame.StyledPanel)
        self.edit_user.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_6 = QHBoxLayout(self.edit_user)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(30, 0, 0, 0)
        self.edit_user_d_arrow = QPushButton(self.edit_user)
        self.edit_user_d_arrow.setObjectName(u"edit_user_d_arrow")
        sizePolicy.setHeightForWidth(self.edit_user_d_arrow.sizePolicy().hasHeightForWidth())
        self.edit_user_d_arrow.setSizePolicy(sizePolicy)
        self.edit_user_d_arrow.setMinimumSize(QSize(23, 0))
        self.edit_user_d_arrow.setMaximumSize(QSize(23, 60))
        self.edit_user_d_arrow.setStyleSheet(u"background-color: #19493F;\n"
"")
        self.edit_user_d_arrow.setIcon(icon1)
        self.edit_user_d_arrow.setIconSize(QSize(23, 18))
        self.edit_user_d_arrow.setFlat(True)

        self.horizontalLayout_6.addWidget(self.edit_user_d_arrow)

        self.edit_user_button = QPushButton(self.edit_user)
        self.edit_user_button.setObjectName(u"edit_user_button")
        self.edit_user_button.setMinimumSize(QSize(122, 0))
        self.edit_user_button.setMaximumSize(QSize(16777215, 60))
        self.edit_user_button.setStyleSheet(u"background-color: #19493F;\n"
"font-size: 14pt;\n"
"color: #ffffff;\n"
"padding: 0px 10px 0px 10px;")
        self.edit_user_button.setFlat(True)

        self.horizontalLayout_6.addWidget(self.edit_user_button)

        self.horizontalSpacer_7 = QSpacerItem(40, 0, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_6.addItem(self.horizontalSpacer_7)


        self.verticalLayout.addWidget(self.edit_user)

        self.line_6 = QFrame(self.groupBox)
        self.line_6.setObjectName(u"line_6")
        sizePolicy3.setHeightForWidth(self.line_6.sizePolicy().hasHeightForWidth())
        self.line_6.setSizePolicy(sizePolicy3)
        self.line_6.setMinimumSize(QSize(0, 2))
        self.line_6.setMaximumSize(QSize(16777215, 2))
        self.line_6.setStyleSheet(u"background-color: #8FE8CA;")
        self.line_6.setFrameShape(QFrame.Shape.HLine)
        self.line_6.setFrameShadow(QFrame.Shadow.Sunken)

        self.verticalLayout.addWidget(self.line_6)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)


        self.verticalLayout_2.addLayout(self.verticalLayout)


        self.gridLayout.addWidget(self.groupBox, 0, 0, 3, 1)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setStyleSheet(u"background-color: rgb(227, 134, 100);")
        self.line.setLineWidth(0)
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)

        self.gridLayout.addWidget(self.line, 1, 1, 1, 1)

        LoadUser.setCentralWidget(self.centralwidget)
        self.frame_4.raise_()
        self.frame_5.raise_()
        self.groupBox.raise_()
        self.line.raise_()
        self.menubar = QMenuBar(LoadUser)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1440, 22))
        LoadUser.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(LoadUser)
        self.statusbar.setObjectName(u"statusbar")
        LoadUser.setStatusBar(self.statusbar)

        self.retranslateUi(LoadUser)

        QMetaObject.connectSlotsByName(LoadUser)
    # setupUi

    def retranslateUi(self, LoadUser):
        LoadUser.setWindowTitle(QCoreApplication.translate("LoadUser", u"Lk", None))
        self.title.setText(QCoreApplication.translate("LoadUser", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.label_5.setText(QCoreApplication.translate("LoadUser", u"\u041f\u0430\u0440\u043e\u043b\u044c*:", None))
        self.lineEdit_5.setPlaceholderText(QCoreApplication.translate("LoadUser", u"0538", None))
        self.lineEdit_4.setPlaceholderText(QCoreApplication.translate("LoadUser", u"\u0421\u0438\u0441\u0442\u0435\u043c\u043d\u044b\u0439 \u0430\u0434\u043c\u0438\u043d\u0438\u0441\u0442\u0440\u0430\u0442\u043e\u0440", None))
        self.label.setText(QCoreApplication.translate("LoadUser", u"\u041a\u043e\u0440\u043f\u043e\u0440\u0430\u0442\u0438\u0432\u043d\u044b\u0439 \u043d\u043e\u043c\u0435\u0440*:", None))
        self.label_3.setText(QCoreApplication.translate("LoadUser", u"\u0424\u0430\u043c\u0438\u043b\u0438\u044f*:", None))
        self.label_6.setText(QCoreApplication.translate("LoadUser", u"\u0418\u043c\u044f*:", None))
        self.lineEdit_3.setPlaceholderText(QCoreApplication.translate("LoadUser", u"\u0418\u0432\u0430\u043d\u043e\u0432\u0438\u0447", None))
        self.lineEdit_7.setPlaceholderText(QCoreApplication.translate("LoadUser", u"ivanov_ii", None))
        self.label_8.setText(QCoreApplication.translate("LoadUser", u"\u0414\u043e\u043b\u0436\u043d\u043e\u0441\u0442\u044c*:", None))
        self.lineEdit_6.setPlaceholderText(QCoreApplication.translate("LoadUser", u"ivanov_ii@yandex.ru", None))
        self.label_4.setText(QCoreApplication.translate("LoadUser", u"\u041b\u043e\u0433\u0438\u043d*:", None))
        self.label_7.setText(QCoreApplication.translate("LoadUser", u"\u041e\u0442\u0447\u0435\u0441\u0442\u0432\u043e:", None))
        self.lineEdit_2.setPlaceholderText(QCoreApplication.translate("LoadUser", u"\u0418\u0432\u0430\u043d", None))
        self.label_2.setText(QCoreApplication.translate("LoadUser", u"\u042d\u043b. \u043f\u043e\u0447\u0442\u0430*:", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("LoadUser", u"\u0418\u0432\u0430\u043d\u043e\u0432", None))
        self.lineEdit_8.setPlaceholderText(QCoreApplication.translate("LoadUser", u"123H56eJ", None))
        self.lk_photo.setText("")
        self.pushButton_2.setText(QCoreApplication.translate("LoadUser", u"\u0417\u0430\u0433\u0440\u0443\u0437\u0438\u0442\u044c \u0444\u043e\u0442\u043e*", None))
        self.photo.setText("")
        self.groupBox.setTitle("")
        self.menu_button.setText("")
        self.load_test_button.setText(QCoreApplication.translate("LoadUser", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u0442\u0435\u0441\u0442", None))
        self.results_button.setText(QCoreApplication.translate("LoadUser", u"\u0420\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442\u044b", None))
        self.users_button.setText(QCoreApplication.translate("LoadUser", u"\u041f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u0438", None))
        self.arrow_button.setText("")
        self.load_user_d_arrow.setText("")
        self.load_user_button.setText(QCoreApplication.translate("LoadUser", u"\u0414\u043e\u0431\u0430\u0432\u0438\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.edit_user_d_arrow.setText("")
        self.edit_user_button.setText(QCoreApplication.translate("LoadUser", u"\u0420\u0435\u0434\u0430\u043a\u0442\u0438\u0440\u043e\u0432\u0430\u0442\u044c \u043f\u043e\u043b\u044c\u0437\u043e\u0432\u0430\u0442\u0435\u043b\u044f", None))
    # retranslateUi

