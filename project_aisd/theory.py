import sqlite3

from PySide6.QtWidgets import QMainWindow
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from ui_theory import Ui_Theory
import router
import res_rc


class Theory(QMainWindow):
    def __init__(self, info, t_info, parent=None):
        super().__init__(parent)
        self.ui = Ui_Theory()
        self.ui.setupUi(self)
        self.user_info = info
        self.test_info = t_info
        self.router = router.Router()
        pix = QPixmap()
        pix.loadFromData(self.user_info[10])
        self.ui.photo.setPixmap(pix)
        self.ui.photo.setScaledContents(True)
        self.ui.test_info.setText(self.test_info[1])

        self.set_text()
        self.ui.theory.verticalScrollBar().valueChanged.connect(self.on_scroll_changed)

        self.ui.read.clicked.connect(self.on_button_clicked)
        self.ui.read.setEnabled(False)

    def set_text(self):
        file = open('/home/ramina/Документы/GitHub/aboba_2/authorization_py/project_aisd/text_example.md')
        self.ui.theory.setMarkdown(file.read())

    def on_scroll_changed(self, value):
        self.ui.read.setEnabled(self.ui.theory.verticalScrollBar().maximum() == value)

    def on_button_clicked(self):
        self.window = self.router.go_to_test(self.user_info, self.test_info)
        self.window.setWindowModality(Qt.ApplicationModal)
        self.window.show()
        self.close()
