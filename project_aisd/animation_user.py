from PySide6.QtGui import QIcon
from PySide6.QtCore import QRect, QSize, QPropertyAnimation, QTimer


class AnimationUser:
    def __init__(self, parent):
        self.parent = parent

    def tests(self, event, t):
        new = self.parent.ui.new_2
        new_text = self.parent.ui.new_3
        new_arrow = self.parent.ui.new_4
        complete = self.parent.ui.complete
        complete_text = self.parent.ui.complete_2
        complete_arrow = self.parent.ui.complete_3

        if not complete.isHidden():
            start_size_complete_text = complete_text.geometry()
            end_size_complete_text = QRect(start_size_complete_text.x(),
                                           start_size_complete_text.y(),
                                           start_size_complete_text.width(), 0)
            start_size_complete_arrow = complete_arrow.geometry()
            end_size_complete_arrow = QRect(start_size_complete_arrow.x(),
                                            start_size_complete_arrow.y(),
                                            start_size_complete_arrow.width(), 0)
            start_size_new_text = new_text.geometry()
            end_size_new_text = QRect(start_size_new_text.x(),
                                      start_size_new_text.y(),
                                      start_size_new_text.width(), 0)
            start_size_new_arrow = new_arrow.geometry()
            end_size_new_arrow = QRect(start_size_new_arrow.x(),
                                       start_size_new_arrow.y(),
                                       start_size_new_arrow.width(), 0)

            self.anim_new = QPropertyAnimation(new, b"minimumSize")
            self.anim_complete = QPropertyAnimation(complete, b"minimumSize")
            self.anim_new_arrow = QPropertyAnimation(new_arrow, b"geometry")
            self.anim_complete_arrow = QPropertyAnimation(
                                                   complete_arrow, b"geometry")
            self.anim_new_text = QPropertyAnimation(new_text, b"geometry")
            self.anim_complete_text = QPropertyAnimation(
                                                   complete_text, b"geometry")

            self.anim_new.setDuration(t)
            self.anim_complete.setDuration(t)
            self.anim_new_arrow.setDuration(t)
            self.anim_complete_arrow.setDuration(t)
            self.anim_new_text.setDuration(t)
            self.anim_complete_text.setDuration(t)

            self.anim_new.setStartValue(QSize(0, 60))
            self.anim_complete.setStartValue(QSize(0, 60))
            self.anim_new_arrow.setStartValue(start_size_new_arrow)
            self.anim_complete_arrow.setStartValue(start_size_complete_arrow)
            self.anim_new_text.setStartValue(start_size_new_text)
            self.anim_complete_text.setStartValue(start_size_complete_text)

            self.anim_new.setEndValue(QSize(0, 0))
            self.anim_complete.setEndValue(QSize(0, 0))
            self.anim_new_arrow.setEndValue(end_size_new_arrow)
            self.anim_complete_arrow.setEndValue(end_size_complete_arrow)
            self.anim_new_text.setEndValue(end_size_new_text)
            self.anim_complete_text.setEndValue(end_size_complete_text)
            self.anim_new.start()
            self.anim_complete.start()
            self.anim_new_arrow.start()
            self.anim_complete_arrow.start()
            self.anim_new_text.start()
            self.anim_complete_text.start()
            self.timer = QTimer(self.parent)
            self.timer.setSingleShot(True)
            self.timer.timeout.connect(self.hide_tests)
            self.timer.start(t)
            self.parent.ui.arrow_button.setIcon(QIcon(':/completed_test_img/arrow(b).png'))

        else:
            self.parent.ui.new_2.show()
            self.parent.ui.complete.show()
            self.parent.ui.line_6.show()
            self.parent.ui.line_7.show()
            new_text.setStyleSheet(
                '''QPushButton{ background-color: rgb(2, 49, 93);
                font-size: 14pt; border: none; }''')
            complete_text.setStyleSheet(
                '''QPushButton{ background-color: rgb(2, 49, 93);
                font-size: 14pt; border: none; }''')
            start_size_complete_text = complete_text.geometry()
            end_size_complete_text = QRect(start_size_complete_text.x(),
                                           start_size_complete_text.y(),
                                           start_size_complete_text.width(),
                                           60)
            start_size_complete_arrow = complete_arrow.geometry()
            end_size_complete_arrow = QRect(start_size_complete_arrow.x(),
                                            start_size_complete_arrow.y(),
                                            start_size_complete_arrow.width(),
                                            60)
            start_size_new_text = new_text.geometry()
            end_size_new_text = QRect(start_size_new_text.x(),
                                      start_size_new_text.y(),
                                      start_size_new_text.width(),
                                      60)
            start_size_new_arrow = new_arrow.geometry()
            end_size_new_arrow = QRect(start_size_new_arrow.x(),
                                       start_size_new_arrow.y(),
                                       start_size_new_arrow.width(),
                                       60)

            self.anim_new = QPropertyAnimation(new, b"minimumSize")
            self.anim_complete = QPropertyAnimation(complete, b"minimumSize")
            self.anim_new_arrow = QPropertyAnimation(new_arrow, b"geometry")
            self.anim_complete_arrow = QPropertyAnimation(complete_arrow,
                                                          b"geometry")
            self.anim_new_text = QPropertyAnimation(new_text, b"geometry")
            self.anim_complete_text = QPropertyAnimation(complete_text,
                                                         b"geometry")

            self.anim_new.setDuration(t)
            self.anim_complete.setDuration(t)
            self.anim_new_arrow.setDuration(t)
            self.anim_complete_arrow.setDuration(t)
            self.anim_new_text.setDuration(t)
            self.anim_complete_text.setDuration(t)

            self.anim_new.setStartValue(QSize(0, 0))
            self.anim_complete.setStartValue(QSize(0, 0))
            self.anim_new_arrow.setStartValue(start_size_new_arrow)
            self.anim_complete_arrow.setStartValue(start_size_complete_arrow)
            self.anim_new_text.setStartValue(start_size_new_text)
            self.anim_complete_text.setStartValue(start_size_complete_text)

            self.anim_new.setEndValue(QSize(0, 60))
            self.anim_complete.setEndValue(QSize(0, 60))
            self.anim_new_arrow.setEndValue(end_size_new_arrow)
            self.anim_complete_arrow.setEndValue(end_size_complete_arrow)
            self.anim_new_text.setEndValue(end_size_new_text)
            self.anim_complete_text.setEndValue(end_size_complete_text)
            self.anim_new.start()
            self.anim_complete.start()
            self.anim_new_arrow.start()
            self.anim_complete_arrow.start()
            self.anim_new_text.start()
            self.anim_complete_text.start()
            self.parent.ui.arrow_button.setIcon(QIcon(':/completed_test_img/down_arrow(b).png'))

    def hide_tests(self):
        self.parent.ui.new_2.hide()
        self.parent.ui.complete.hide()
        self.parent.ui.line_6.hide()
        self.parent.ui.line_7.hide()

    def hide(self):
        self.parent.ui.lk.hide()
        self.parent.ui.my_tests.hide()
        self.parent.ui.line_4.hide()
        self.parent.ui.line_5.hide()
        self.parent.ui.menu_button.setStyleSheet(
            '''QPushButton{ background-color: rgb(2, 49, 93); border-radius: 25;
            background-image: url(:/completed_test_img/menu.png); border: none;}''')
        self.parent.ui.frame_3.setStyleSheet(
            "QFrame{ background-color: rgb(2, 49, 93); border: none; }")
        self.parent.ui.frame.setStyleSheet(
            "QFrame{ background-color: rgb(2, 49, 93); border: none; }")
        self.parent.ui.groupBox.setStyleSheet(
            "QGroupBox { background-color: rgb(2, 49, 93); border: none;}")

    def menu_button_clicked(self, t):
        group = self.parent.ui.groupBox
        if not self.parent.ui.lk.isHidden():
            if not self.parent.ui.complete.isHidden():
                self.tests(0, t)
            self.anim = QPropertyAnimation(group, b"maximumWidth")
            self.anim.setDuration(t)
            self.anim.setStartValue(360)
            self.anim.setEndValue(70)
            self.anim.start()
            self.timer = QTimer(self.parent)
            self.timer.setSingleShot(True)
            self.timer.timeout.connect(self.hide)
            self.timer.start(t)
        else:
            self.anim = QPropertyAnimation(group, b"maximumWidth")
            self.anim.setDuration(t)
            self.anim.setStartValue(70)
            self.anim.setEndValue(360)
            self.anim.start()
            self.parent.ui.lk.show()
            self.parent.ui.my_tests.show()
            self.parent.ui.line_4.show()
            self.parent.ui.line_5.show()
            self.parent.ui.menu_button.setStyleSheet(
                '''QPushButton{ background-color: rgb(0, 69, 126);border-radius: 25;
                background-image: url(:/completed_test_img/menu.png); border: none;}''')
            self.parent.ui.frame_3.setStyleSheet(
                "QFrame{ background-color: rgb(0, 69, 126); border: none; }")
            self.parent.ui.frame.setStyleSheet(
                "QFrame{ background-color: rgb(0, 69, 126); border: none; }")
            self.parent.ui.groupBox.setStyleSheet(
                '''QGroupBox { background-color: rgb(0, 69, 126);
                border: none; }''')
            self.parent.ui.lk.setStyleSheet(
                "QFrame{ background-color: rgb(0, 69, 126); border: none; }")
            self.parent.ui.my_tests.setStyleSheet(
                "QFrame{ background-color: rgb(0, 69, 126); border: none; }")
            self.parent.ui.arrow_button.setStyleSheet(
                '''QPushButton{ background-color: rgb(0, 69, 126);
                border: none;}''')
            self.parent.ui.lk_button.setStyleSheet(
                '''QPushButton{ background-color: rgb(0, 69, 126);
                font-size: 14pt; border: none;}''')
            self.parent.ui.my_tests_button.setStyleSheet(
                '''QPushButton{ background-color: rgb(0, 69, 126);
                font-size: 14pt; border: none;}''')
