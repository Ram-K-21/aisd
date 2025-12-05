import sqlite3

from PySide6.QtWidgets import QMainWindow, QTableView, QHeaderView, QTableWidgetItem
from PySide6.QtGui import QPixmap

from ui_edit_user import Ui_EditUser
import router
import res_rc


class EditUser(QMainWindow):
    def __init__(self, info, parent=None):
        super().__init__(parent)
        self.ui = Ui_EditUser()
        self.ui.setupUi(self)
        self.router = router.Router()
        self.animation = self.router.animation_hr(self)
        self.user_info = info
        self.animation.menu_button_clicked(0)
#        pix = QPixmap()
#        pix.loadFromData(self.user_info[10])
#        self.ui.photo.setPixmap(pix)
#        self.ui.photo.setScaledContents(True)
        self.ui.menu_button.clicked.connect(lambda checked: self.animation.menu_button_clicked(150))
        self.ui.users.mousePressEvent = self.animation.tests(0, 150)
        self.ui.users_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
        self.ui.arrow_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
#        self.ui.complete.mousePressEvent = self.show_complete_window
#        self.ui.complete_2.clicked.connect(self.show_complete_window)
#        self.ui.complete_3.clicked.connect(self.show_complete_window)
#        self.ui.lk.mousePressEvent = self.show_lk_window
#        self.ui.lk_button.clicked.connect(self.show_lk_window)
#        self.ui.results.mousePressEvent = self.show_lk_window
#        self.ui.lk_button.clicked.connect(self.show_lk_window)

        self.ui.table.setColumnCount(7)
#        self.ui.table.setStyleSheet('''
#        QTableWidget {
#            background-color: lightblue;
#            selection-background-color: blue;
#            selection-color: white;
#            gridline-color: black;
#            border: 2px solid grey;
#        }

#        QHeaderView::section {
#            background-color: lightgrey;
#            padding: 2px;
#            border: none;
#            margin: 2px;


#        ''')
        self.ui.table.setStyleSheet('''
        QHeaderView::section::vertical{
            border: 2px solid #9DA2B0;
            border-top: none;
            background-color: #19493F;
            qproperty-defaultAlignment: AlignHCenter AlignVCenter;
        }
        QHeaderView::section::horizontal{
            border: 2px solid #9DA2B0;
            border-left: none;
            background-color: #19493F;
            qproperty-defaultAlignment: AlignHCenter AlignVCenter;
        }
        QHeaderView {
            qproperty-defaultAlignment: AlignHCenter AlignVCenter;
        }
        QTableCornerButton::section{
            border: none;
        }
        ''')
        self.ui.table.setSelectionMode(QTableView.SingleSelection)
        self.ui.table.setSelectionBehavior(QTableView.SelectRows)
        self.ui.table.setHorizontalHeaderLabels(['Фамилия', 'Имя', 'Отчество', 'Компания', 'Корпоративный номер', 'Должность', 'Логин'])
        self.ui.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.ui.table.horizontalHeader().setStretchLastSection(True)
#        self.ui.table.setAlternatingRowColors(True)
        self.ui.table.setRowCount(5)
        self.ui.table.insertRow(5)
        for row in range(6):
            for column in range(7):
                self.ui.table.setItem(row, column, QTableWidgetItem())
        file = open('db.txt', 'r')
        for i in range(6):
            line = file.readline().split('.')
            self.ui.table.item(i, 0).setText(line[0])
            self.ui.table.item(i, 1).setText(line[1])
            self.ui.table.item(i, 2).setText(line[2])
            self.ui.table.item(i, 3).setText(line[3])
            self.ui.table.item(i, 4).setText(line[4])
            self.ui.table.item(i, 5).setText(line[5])
            self.ui.table.item(i, 6).setText(line[6])

