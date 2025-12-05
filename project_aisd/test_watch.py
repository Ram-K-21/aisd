import sqlite3
#import random

from PySide6.QtWidgets import QMainWindow, QPushButton, QVBoxLayout, QWidget
from PySide6.QtGui import QPixmap

from ui_test_watch import Ui_TestWatch
import res_rc


class TestWatch(QMainWindow):
    def __init__(self, info, t_info, t_done_info, parent=None):
        super().__init__(parent)
        self.ui = Ui_TestWatch()
        self.ui.setupUi(self)
        self.user_info = info
        self.test_info = t_info
        self.done_test_info = t_done_info
        self.questions = self.test_info[5].split('\n')
        connection = sqlite3.connect('/home/ramina/Документы/GitHub/aboba_2/authorization_py/database.db')
        cursor = connection.cursor()
        self.answers_info = cursor.execute('SELECT * FROM answers WHERE test_id=?', (self.test_info[0], )).fetchall()[0]
        self.results_info = cursor.execute('SELECT * FROM results WHERE test_id=? AND user_id=?', (self.test_info[0], self.user_info[0])).fetchall()[0]
        connection.close()
        t = self.answers_info[2].split('/~/')
        self.answers = [[] for i in range(self.test_info[3])]
        for i in range(len(t)):
            self.answers[i] = t[i].split('\n')
        pix = QPixmap()
        pix.loadFromData(self.user_info[10])
        self.ui.photo.setPixmap(pix)
        self.ui.photo.setScaledContents(True)
        self.ui.test_info.setText(self.test_info[1] + ': ' + str(self.done_test_info[5]) + '%')
        self.results = self.dec_convert_to(self.results_info[3], 2)
        self.selected_answers = self.dec_convert_to(self.results_info[4], 5)
        self.fill_questions_area()
        self.cur_question = 0
        self.change_question(self.cur_question)
        self.ui.arrow_left.clicked.connect(self.arrow_left_clicked)
        self.ui.arrow_right.clicked.connect(self.arrow_right_clicked)

    def dec_convert_to(self, n, base):
        digits = '0123456789'
        if base > len(digits): return None
        result = [0] * self.test_info[3]
        i = self.test_info[3] - 1
        while n > 0:
            result[i] = int(digits[n % base])
            n //= base
            i -= 1
        return result

    def fill_questions_area(self):
        self.grid = QVBoxLayout()
        self.grid.setContentsMargins(5, 5, 5, 5)
        self.grid.setSpacing(10)
        for i in range(self.test_info[3]):
            question_button = QPushButton(str(i + 1))
            if self.results[i] == 1:
                question_button.setStyleSheet('''
                        QPushButton{
                        background-color: #55A67F;
                        color: #FFFFFF;
                        font-size: 17pt;
                        font-weight: bold;
                        border: 0px;
                        border-radius: 5;
                        }''')
            else:
                question_button.setStyleSheet('''
                        QPushButton{
                        background-color: #D05252;
                        color: #FFFFFF;
                        font-size: 17pt;
                        font-weight: bold;
                        border: 0px;
                        border-radius: 5;
                        }''')
            question_button.setMaximumHeight(40)
            question_button.setMinimumHeight(40)
            question_button.setMaximumWidth(40)
            question_button.setMinimumWidth(40)
            self.grid.addWidget(question_button, i)
            question_button.clicked.connect(lambda checked, i=i: self.change_question(i))
        w = QWidget()
        w.setLayout(self.grid)
        self.ui.questions_area.setWidget(w)

    def check_answer_buttons(self):
        button = self.grid.itemAt(self.cur_question).widget()
        if self.results[self.cur_question] == 1:
            button.setStyleSheet('''
            QPushButton{
            background-color: #55A67F;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 0px;
            border-radius: 5;
            }''')
        else:
            button.setStyleSheet('''
            QPushButton{
            background-color: #D05252;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 0px;
            border-radius: 5;
            }''')

    def arrow_left_clicked(self):
        self.change_question(self.cur_question - 1)

    def arrow_right_clicked(self):
        if self.ui.arrow_right.text() == '':
            self.change_question(self.cur_question + 1)

    def change_question(self, next_question):
        self.check_answer_buttons()
        self.change_questions_scroll_area(next_question)
        self.cur_question = next_question
        button = self.grid.itemAt(self.cur_question).widget()
        if self.results[self.cur_question] == 1:
            self.ui.points.setText('1 балл')
            button.setStyleSheet('''
            QPushButton{
            background-color: #55A67F;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 2px solid #FFFFFF;
            border-radius: 5;
            }''')
        else:
            self.ui.points.setText('0 баллов')
            button.setStyleSheet('''
            QPushButton{
            background-color: #D05252;
            color: #FFFFFF;
            font-size: 17pt;
            font-weight: bold;
            border: 2px solid #FFFFFF;
            border-radius: 5;
            }''')

    def change_questions_scroll_area(self, next_question):
        self.ui.question.setText(self.questions[next_question])
        if self.cur_question == next_question:
            if self.selected_answers[next_question] != 0:
                self.ui.radio_buttons.itemAt(self.selected_answers[next_question] - 1).widget().setChecked(True)
        else:
            if self.selected_answers[next_question] != self.selected_answers[self.cur_question]:
                if self.selected_answers[next_question] != 0:
                    self.ui.radio_buttons.itemAt(self.selected_answers[next_question] - 1).widget().setChecked(True)
                else:
                    self.ui.radio_buttons.itemAt(self.selected_answers[self.cur_question] - 1).widget().setAutoExclusive(False)
                    self.ui.radio_buttons.itemAt(self.selected_answers[self.cur_question] - 1).widget().setChecked(False)
                    self.ui.radio_buttons.itemAt(self.selected_answers[self.cur_question] - 1).widget().repaint()
                    self.ui.radio_buttons.itemAt(self.selected_answers[self.cur_question] - 1).widget().setAutoExclusive(True)
        self.ui.answer_1.setText(self.answers[next_question][0])
        self.ui.answer_2.setText(self.answers[next_question][1])
        self.ui.answer_3.setText(self.answers[next_question][2])
        self.ui.answer_4.setText(self.answers[next_question][3])

        if next_question == 0:
            self.ui.arrow_left.hide()
        else:
            self.ui.arrow_left.show()
        if next_question == self.test_info[3] - 1:
            self.ui.arrow_right.hide()
        else:
            self.ui.arrow_right.show()
