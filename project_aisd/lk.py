import sqlite3

from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QPixmap

from ui_lk import Ui_Lk
import router
import res_rc


class Lk(QMainWindow):
    def __init__(self, info, parent=None):
        super().__init__(parent)
        self.ui = Ui_Lk()
        self.ui.setupUi(self)
        self.router = router.Router()
        self.animation = self.router.animation_user(self)
        self.user_info = info
        self.ui.fio.setText(self.user_info[3] + ' ' + self.user_info[4] + ' ' + self.user_info[5])
        self.ui.position.setText(self.user_info[6])
        connection = sqlite3.connect('/home/ramina/Документы/GitHub/aboba_2/authorization_py/database.db')
        cursor = connection.cursor()
        company = cursor.execute('SELECT * FROM companies WHERE id=?', (self.user_info[1], )).fetchall()[0][1]
        connection.close()
        self.ui.company.setText(company)
        self.ui.mail.setText(self.user_info[7])
        self.ui.personal_num.setText(self.user_info[2])
        pix = QPixmap()
        pix.loadFromData(self.user_info[10])
        self.ui.lk_photo.setPixmap(pix)
        self.ui.lk_photo.setScaledContents(True)
        self.ui.photo.setPixmap(pix)
        self.ui.photo.setScaledContents(True)
        self.animation.menu_button_clicked(0)
        self.ui.menu_button.clicked.connect(lambda checked: self.animation.menu_button_clicked(150))
        self.ui.my_tests.mousePressEvent = self.animation.tests(0, 150)
        self.ui.my_tests_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
        self.ui.arrow_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
        self.ui.new_2.mousePressEvent = self.show_new_window
        self.ui.new_3.clicked.connect(self.show_new_window)
        self.ui.new_4.clicked.connect(self.show_new_window)
        self.ui.complete.mousePressEvent = self.show_complete_window
        self.ui.complete_2.clicked.connect(self.show_complete_window)
        self.ui.complete_3.clicked.connect(self.show_complete_window)

    def show_new_window(self):
        self.window = self.router.go_to_new_tests(self.user_info)
        self.window.show()
        self.close()

    def show_complete_window(self):
        self.window = self.router.go_to_completed_tests(self.user_info)
        self.window.show()
        self.close()

