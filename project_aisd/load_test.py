import sqlite3

from PySide6.QtWidgets import QMainWindow, QGridLayout, QLabel, QRadioButton, QVBoxLayout, QHBoxLayout, QLineEdit, QWidget, QSpacerItem, QSizePolicy, QPushButton
from PySide6.QtGui import QPixmap
from PySide6.QtCore import QTimer

from ui_load_test import Ui_LoadTest
import router
import res_rc


class LoadTest(QMainWindow):
    def __init__(self, info, parent=None):
        super().__init__(parent)
        self.ui = Ui_LoadTest()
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

#        self.ui.radioButton_3.clicked.connect(lambda checked, i=0: self.timer_event(i))
#        self.timer = QTimer()
#        self.timer.timeout.connect(self.timer_event)
#        self.timer.start(250)
#        print(self.ui.scrollAreaWidgetContents_3.children()[0].children())
#        self.ui.add_button.clicked.connect(self.add_question_form)


#    def add_question_form(self):
#        widget = self.ui.scrollAreaWidgetContents_3.children()[0]
#        widget.addWidget(widget.children()[0], 1)
        self.main_grid = QVBoxLayout()
        self.main_grid.setContentsMargins(0, 0, 160, 0)
        self.main_grid.setSpacing(30)
        title = QLabel('Название теста: ')
        title_text = QLineEdit()
        title_text.setStyleSheet('''padding: 0px 0px 0px 5px;
        border: 2px solid #9DA2B0;
        border-radius: 10;
        font-size: 18px;
        color: #D1D1D1;''')
        self.count_of_question = 0
        title_grid = QHBoxLayout()
        title_grid.setSpacing(10)
        title_grid.addWidget(title)
        title_grid.addWidget(title_text)
        title_grid.addItem(QSpacerItem(1, 1, QSizePolicy.Expanding, QSizePolicy.Minimum))
        self.main_grid.addItem(title_grid)
        self.add_question_form()


    def add_question_form(self):
        if self.count_of_question != 0:
            self.main_grid.takeAt(self.main_grid.count() - 3)
            self.main_grid.takeAt(self.main_grid.count() - 2)
            self.main_grid.takeAt(self.main_grid.count() - 1)
        self.count_of_question += 1
        self.question_form_grid = QVBoxLayout()
        self.question_form_grid.setSpacing(15)
        type_question = QLabel(str(self.count_of_question) + '. Тип вопроса:')
        self.question_form_grid.addWidget(type_question)
        type_question_grid = QVBoxLayout()
        type_question_grid.setContentsMargins(15, 0, 0, 0)
        type_question_grid.setSpacing(5)
        labels = ['Одинарная выборка', 'Множественная выборка', 'Альтернативное тестовое задание', 'Текст вопроса: ', 'Высказывания: ',
        'Варианты ответов: ']
        for i in range(3):
            type = QRadioButton(str(labels[i]))
            type.setStyleSheet('''QRadioButton{
            font-size: 18px;
            }
            QRadioButton::indicator:unchecked{
                    background-image: url(:/load_test_img/unchecked_square.png);
            }
            QRadioButton::indicator:checked{
                    background-image: url(:/load_test_img/checked_square.png);
            }''')
            if i == 2:
                type.clicked.connect(self.utterance_enabled_true)
            else:
                type.clicked.connect(self.utterance_enabled_false)
            type_question_grid.addWidget(type)
        self.question_form_grid.addItem(type_question_grid)
        fields_grid = QGridLayout()
        fields_grid.setContentsMargins(15, 0, 0, 0)
        fields_grid.setSpacing(10)
        fields_grid.setVerticalSpacing(10)
        for i in range(3, 6):
            field = QLabel(str(labels[i]))
            field_text = QLineEdit()
            field_text.setStyleSheet('''padding: 0px 0px 0px 5px;
            border: 2px solid #9DA2B0;
            border-radius: 10;
            font-size: 18px;
            color: #D1D1D1;''')
            if i == 4:
                field_text.setEnabled(False)
            fields_grid.addWidget(field, i - 3, 0)
            fields_grid.addWidget(field_text, i - 3, 1)
        self.question_form_grid.addItem(fields_grid)
        self.main_grid.addItem(self.question_form_grid)
        self.add_button_grid = QHBoxLayout()
        add_button = QPushButton('➕ Добавить')
        add_button.setStyleSheet('''background: #FEA465;
        border-radius: 5;
        font-size: 18px;
        padding: 3px 20px 4px 20px;''')
        add_button.clicked.connect(self.add_question_form)
        self.add_button_grid.addWidget(add_button)
        self.add_button_grid.addItem(QSpacerItem(1, 1, QSizePolicy.Expanding, QSizePolicy.Minimum))
        self.main_grid.addItem(self.add_button_grid)
        self.main_grid.addItem(QSpacerItem(1, 1, QSizePolicy.Minimum, QSizePolicy.Expanding))
        self.load_button_grid = QHBoxLayout()
        load_button = QPushButton('Загрузить тест')
        load_button.setStyleSheet('''background: #FEA465;
        border-radius: 10;
        font-size: 18px;
        padding: 3px 20px 4px 20px;''')
#        load_button.clicked.connect(self.add_question_form)
        self.load_button_grid.addItem(QSpacerItem(1, 1, QSizePolicy.Expanding, QSizePolicy.Minimum))
        self.load_button_grid.addWidget(load_button)
        self.main_grid.addItem(self.load_button_grid)
        self.main_widget = QWidget()
        self.main_widget.setLayout(self.main_grid)
        self.ui.scrollArea.setWidget(self.main_widget)
        self.ui.scrollArea.verticalScrollBar().setValue(self.ui.scrollArea.verticalScrollBar().maximum())

    def utterance_enabled_true(self):
        self.main_grid.itemAt(self.count_of_question).itemAt(2).itemAtPosition(1, 1).widget().setEnabled(True)

    def utterance_enabled_false(self):
        self.main_grid.itemAt(self.count_of_question).itemAt(2).itemAtPosition(1, 1).widget().setEnabled(False)


