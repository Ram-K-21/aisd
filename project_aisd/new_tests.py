import sqlite3

from PySide6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QFrame, QSizePolicy, QLabel, QHBoxLayout, QWidget, QSpacerItem
from PySide6.QtGui import QPixmap

from ui_new_tests import Ui_NewTests
import router
import res_rc


class NewTests(QMainWindow):
    def __init__(self, info, parent=None):
        super().__init__(parent)
        self.ui = Ui_NewTests()
        self.ui.setupUi(self)
        self.router = router.Router()
        self.animation = self.router.animation_user(self)
        self.user_info = info
        self.animation.menu_button_clicked(0)
        pix = QPixmap()
        pix.loadFromData(self.user_info[10])
        self.ui.photo.setPixmap(pix)
        self.ui.photo.setScaledContents(True)
        connection = sqlite3.connect('/home/ramina/Документы/GitHub/aboba_2/authorization_py/database.db')
        cursor = connection.cursor()
        count = cursor.execute('''SELECT COUNT(company_id) FROM tests WHERE company_id = ?
        AND NOT EXISTS (
        SELECT 1 FROM results WHERE tests.id = results.test_id AND results.user_id = ?)''',
        (self.user_info[1], self.user_info[0])).fetchone()[0]
        if count != 0:
            self.tests_info = cursor.execute('''SELECT * FROM tests WHERE company_id = ?
            AND NOT EXISTS (
            SELECT 1 FROM results WHERE tests.id = results.test_id AND results.user_id = ?)''',
            (self.user_info[1], self.user_info[0])).fetchall()
        connection.close()
        grid = QVBoxLayout()
        grid.setContentsMargins(40, 10, 40, 10)
        grid.setSpacing(30)
        for i in range(count):
            frame = QFrame()
            button = QPushButton()
            button.setText('Выполнить')
            button.setStyleSheet('''QPushButton{background-color: #FFA566; border-radius: 20; color: #FFFFFF; font-size: 17pt; font-weight: bold;}
            QPushButton:pressed{color: #FFFFFF; background-color: #FF8936; border-radius: 20;}''')
            button.setMaximumHeight(50)
            button.setMinimumHeight(40)
            button.setMaximumWidth(400)
            button.setMinimumWidth(200)
            button.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Preferred)
            grid_button = QVBoxLayout()
            grid_button.addWidget(button)
            label_title = QLabel()
            label_title.setText(self.tests_info[i][1])
            label_title.setStyleSheet('QLabel{color: #FFFFFF; font-size: 18pt; font-weight: bold;}')
            label_res = QLabel()
            label_res.setText(f'<b>{self.tests_info[i][3]}</b> вопросов')
            label_res.setStyleSheet('QLabel{color: #FFFFFF; font-size: 13pt;}')
            label_status = QLabel()
            label_status.setText(f'до <b>{self.tests_info[i][2]}</b>')
            label_status.setStyleSheet('QLabel{color: #FFFFFF; font-size: 13pt;}')
            grid_labels = QVBoxLayout()
            grid_labels.addWidget(label_title)
            grid_labels.addWidget(label_res)
            grid_labels.addWidget(label_status)
            grid_labels.setContentsMargins(0, 0, 0, 0)
            grid_labels.setSpacing(10)
            grid_frame = QHBoxLayout()
            grid_frame.addLayout(grid_labels)
            grid_frame.addLayout(grid_button)
            grid_frame.setContentsMargins(50, 20, 50, 20)
            frame.setMinimumHeight(135)
            frame.setMinimumWidth(450)
            frame.setMaximumHeight(170)
            frame.setMaximumWidth(1500)
            frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
            frame.setStyleSheet('QFrame {background-color: #806592; border-radius: 25;}')
            frame.setLayout(grid_frame)
            grid.addWidget(frame, i)
            button.clicked.connect(lambda checked, i=i: self.show_test_window(i))
        vertical_spacer = QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding)
        grid.addItem(vertical_spacer)
        w = QWidget()
        w.setLayout(grid)
        self.ui.scrollArea.setWidget(w)
        self.ui.menu_button.clicked.connect(lambda checked: self.animation.menu_button_clicked(150))
        self.ui.my_tests.mousePressEvent = self.animation.tests(0, 150)
        self.ui.my_tests_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
        self.ui.arrow_button.clicked.connect(lambda checked: self.animation.tests(0, 150))
        self.ui.complete.mousePressEvent = self.show_complete_window
        self.ui.complete_2.clicked.connect(self.show_complete_window)
        self.ui.complete_3.clicked.connect(self.show_complete_window)
        self.ui.lk.mousePressEvent = self.show_lk_window
        self.ui.lk_button.clicked.connect(self.show_lk_window)

    def show_test_window(self, i):
        self.window = self.router.go_to_test_theory(self.user_info, self.tests_info[i])
        self.window.show()

    def show_complete_window(self):
        self.window = self.router.go_to_completed_tests(self.user_info)
        self.window.show()
        self.close()

    def show_lk_window(self):
        self.window = self.router.go_to_lk(self.user_info)
        self.window.show()
        self.close()
