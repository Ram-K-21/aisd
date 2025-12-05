import sqlite3
import random

from PySide6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget, QLCDNumber
from PySide6.QtGui import QPixmap
from PySide6.QtCore import QTimer, QTime

from ui_test import Ui_Test
import res_rc


class Test(QMainWindow):
    def __init__(self, info, t_info, parent=None):
        super().__init__(parent)
        self.ui = Ui_Test()
        self.ui.setupUi(self)
        self.user_info = info
        self.test_info = t_info
        self.questions = self.test_info[5].split('\n')
        connection = sqlite3.connect('/home/ramina/Документы/GitHub/aboba_2/authorization_py/database.db')
        cursor = connection.cursor()
        self.answers_info = cursor.execute('SELECT * FROM answers WHERE test_id=?', (self.test_info[0], )).fetchall()[0]
        self.shuffle_answ()
        connection.close()
        self.selected_answers_bd = [0] * self.test_info[3]
        self.selected_answers = [0] * self.test_info[3]
        self.results = [0] * self.test_info[3]
        pix = QPixmap()
        pix.loadFromData(self.user_info[10])
        self.ui.photo.setPixmap(pix)
        self.ui.photo.setScaledContents(True)
        self.create_timer()
        self.fill_questions_area()
        self.cur_question = 0
        self.change_question(self.cur_question)
        self.ui.early_done_test.clicked.connect(self.test_completion)
        self.ui.arrow_left.clicked.connect(self.arrow_left_clicked)
        self.ui.arrow_right.clicked.connect(self.arrow_right_clicked)

    def shuffle_answ(self):
        t = self.answers_info[2].split('/~/')
        self.answers = [[] for i in range(self.test_info[3])]
        self.answers_shuffle = [[] for i in range(self.test_info[3])]
        for i in range(len(t)):
            self.answers[i] = t[i].split('\n')
            self.answers_shuffle[i] = random.sample(self.answers[i], len(self.answers[i]))

    def fill_questions_area(self):
        self.grid = QVBoxLayout()
        self.grid.setContentsMargins(5, 5, 5, 5)
        self.grid.setSpacing(10)
        for i in range(self.test_info[3]):
            question_button = QPushButton(str(i + 1))
            question_button.setStyleSheet('''
            QPushButton{
            background-color: #5BA0BF;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 0px;
            border-radius: 5;
            }
            ''')
            question_button.setMaximumHeight(40)
            question_button.setMinimumHeight(40)
            question_button.setMaximumWidth(40)
            question_button.setMinimumWidth(40)
            self.grid.addWidget(question_button, i)
            question_button.clicked.connect(lambda checked, i=i: self.change_question(i))
        w = QWidget()
        w.setLayout(self.grid)
        self.ui.questions_area.setWidget(w)

    def create_timer(self):
        self.ui.timer_clock.setSegmentStyle(QLCDNumber.Flat)
        self.ui.timer_clock.setDigitCount(8)
        self.time = QTime(self.test_info[6], self.test_info[7], self.test_info[8])
        self.timer = QTimer()
        self.timer.timeout.connect(self.timer_event)
        self.timer.start(1000)

    def timer_event(self):
        if self.time.hour() == 0 and self.time.minute() == 0 and self.time.second() == 0:
            self.test_completion()
        else:
            self.time = self.time.addSecs(-1)
            self.ui.timer_clock.display(self.time.toString("hh:mm:ss"))

    def arrow_left_clicked(self):
        self.change_question(self.cur_question - 1)

    def arrow_right_clicked(self):
        if self.ui.arrow_right.text() == '':
            self.change_question(self.cur_question + 1)
        else:
            self.test_completion()

    def test_completion(self):
        self.check_answer_buttons()
        connection = sqlite3.connect('/home/ramina/Документы/GitHub/aboba_2/authorization_py/database.db')
        cursor = connection.cursor()
        cursor.execute('INSERT INTO results (user_id, test_id, results, selected_answers, done_percent) VALUES(?, ?, ?, ?, ?)',
        (self.user_info[0], self.test_info[0], int(''.join(map(str, self.results)), base=2), int(''.join(map(str, self.selected_answers_bd)), base=5), round(self.results.count(1) * 100 / self.test_info[3])))
        connection.commit()
        connection.close()
        self.close()

    def check_answer_buttons(self):
        button = self.grid.itemAt(self.cur_question).widget()
        checked = -1
        for i in range(4):
            if self.ui.radio_buttons.itemAt(i).widget().isChecked():
                checked = i
                break
        if checked != -1:
            for i in range(len(self.answers[self.cur_question])):
                if self.answers_shuffle[self.cur_question][checked] == self.answers[self.cur_question][i]:
                    self.selected_answers_bd[self.cur_question] = i + 1
                    break
            self.selected_answers[self.cur_question] = checked
            button.setStyleSheet('''
            QPushButton{
            background-color: #806592;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 0px;
            border-radius: 5;
            }''')
        else:
            button.setStyleSheet('''
            QPushButton{
            background-color: #5BA0BF;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 0px;
            border-radius: 5;
            }''')
        if self.answers_shuffle[self.cur_question][checked] == self.answers[self.cur_question][0]:
            self.results[self.cur_question] = 1

    def change_question(self, next_question):
        self.check_answer_buttons()
        self.change_questions_scroll_area(next_question)
        self.cur_question = next_question
        button = self.grid.itemAt(self.cur_question).widget()
        if button.palette().color(button.backgroundRole()).name() == '#806592':
            self.ui.radio_buttons.itemAt(self.selected_answers[self.cur_question]).widget().setChecked(True)
            button.setStyleSheet('''
            QPushButton{
            background-color: #806592;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 2px solid #FFFFFF;
            border-radius: 5;
            }''')
        else:
            button.setStyleSheet('''
            QPushButton{
            background-color: #5BA0BF;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 2px solid #FFFFFF;
            border-radius: 5;
            }''')

    def change_questions_scroll_area(self, next_question):
        self.ui.question.setText(self.questions[next_question])
        self.ui.answer_1.setAutoExclusive(False)
        self.ui.answer_2.setAutoExclusive(False)
        self.ui.answer_3.setAutoExclusive(False)
        self.ui.answer_4.setAutoExclusive(False)
        self.ui.answer_1.setChecked(False)
        self.ui.answer_2.setChecked(False)
        self.ui.answer_3.setChecked(False)
        self.ui.answer_4.setChecked(False)
        self.ui.answer_1.repaint()
        self.ui.answer_2.repaint()
        self.ui.answer_3.repaint()
        self.ui.answer_4.repaint()
        self.ui.answer_1.setAutoExclusive(True)
        self.ui.answer_2.setAutoExclusive(True)
        self.ui.answer_3.setAutoExclusive(True)
        self.ui.answer_4.setAutoExclusive(True)
        self.ui.answer_1.setText(self.answers_shuffle[next_question][0])
        self.ui.answer_2.setText(self.answers_shuffle[next_question][1])
        self.ui.answer_3.setText(self.answers_shuffle[next_question][2])
        self.ui.answer_4.setText(self.answers_shuffle[next_question][3])
        if next_question == 0:
            self.ui.arrow_left.hide()
        else:
            self.ui.arrow_left.show()
        if next_question == self.test_info[3] - 1:
            self.ui.arrow_right.setMaximumWidth(200)
            self.ui.arrow_right.setStyleSheet('''QPushButton{
            font-size: 15pt;
            background-color: rgb(255, 165, 102);
            border-radius: 10;
            padding: 6px 15px 8px 15px;
            }
            QPushButton:pressed{
            color: #FFFFFF;
            background-color: #FF8936;
             border-radius: 10;
            padding: 6px 15px 8px 15px;
            }''')
            self.ui.arrow_right.setText('Завершить тест')
        else:
            self.ui.arrow_right.setMaximumWidth(24)
            self.ui.arrow_right.setStyleSheet('''QPushButton{
            background-image: url(:/test/arrow_right.png);
            background-repeat: none;
            }''')
            self.ui.arrow_right.setText('')
