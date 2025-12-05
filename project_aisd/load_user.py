import sqlite3

from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QPixmap

from ui_load_user import Ui_LoadUser
import router
import res_rc


class LoadUser(QMainWindow):
    def __init__(self, info, parent=None):
        super().__init__(parent)
        self.ui = Ui_LoadUser()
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
