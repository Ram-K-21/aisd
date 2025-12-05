from PySide6.QtGui import QIcon
from PySide6.QtCore import QRect, QSize, QPropertyAnimation, QTimer


class AnimationHR:
    def __init__(self, parent):
        self.parent = parent

    def tests(self, event, t):
        load_user = self.parent.ui.load_user
        load_user_text = self.parent.ui.load_user_button
        load_user_arrow = self.parent.ui.load_user_d_arrow
        edit_user = self.parent.ui.edit_user
        edit_user_text = self.parent.ui.edit_user_button
        edit_user_arrow = self.parent.ui.edit_user_d_arrow

        if not edit_user.isHidden():
            start_size_edit_user_text = edit_user_text.geometry()
            end_size_edit_user_text = QRect(start_size_edit_user_text.x(),
                                           start_size_edit_user_text.y(),
                                           start_size_edit_user_text.width(), 0)
            start_size_edit_user_arrow = edit_user_arrow.geometry()
            end_size_edit_user_arrow = QRect(start_size_edit_user_arrow.x(),
                                            start_size_edit_user_arrow.y(),
                                            start_size_edit_user_arrow.width(), 0)
            start_size_load_user_text = load_user_text.geometry()
            end_size_load_user_text = QRect(start_size_load_user_text.x(),
                                      start_size_load_user_text.y(),
                                      start_size_load_user_text.width(), 0)
            start_size_load_user_arrow = load_user_arrow.geometry()
            end_size_load_user_arrow = QRect(start_size_load_user_arrow.x(),
                                       start_size_load_user_arrow.y(),
                                       start_size_load_user_arrow.width(), 0)

            self.anim_load_user = QPropertyAnimation(load_user, b"minimumSize")
            self.anim_edit_user = QPropertyAnimation(edit_user, b"minimumSize")
            self.anim_load_user_arrow = QPropertyAnimation(load_user_arrow, b"geometry")
            self.anim_edit_user_arrow = QPropertyAnimation(
                                                   edit_user_arrow, b"geometry")
            self.anim_load_user_text = QPropertyAnimation(load_user_text, b"geometry")
            self.anim_edit_user_text = QPropertyAnimation(
                                                   edit_user_text, b"geometry")

            self.anim_load_user.setDuration(t)
            self.anim_edit_user.setDuration(t)
            self.anim_load_user_arrow.setDuration(t)
            self.anim_edit_user_arrow.setDuration(t)
            self.anim_load_user_text.setDuration(t)
            self.anim_edit_user_text.setDuration(t)

            self.anim_load_user.setStartValue(QSize(0, 60))
            self.anim_edit_user.setStartValue(QSize(0, 60))
            self.anim_load_user_arrow.setStartValue(start_size_load_user_arrow)
            self.anim_edit_user_arrow.setStartValue(start_size_edit_user_arrow)
            self.anim_load_user_text.setStartValue(start_size_load_user_text)
            self.anim_edit_user_text.setStartValue(start_size_edit_user_text)

            self.anim_load_user.setEndValue(QSize(0, 0))
            self.anim_edit_user.setEndValue(QSize(0, 0))
            self.anim_load_user_arrow.setEndValue(end_size_load_user_arrow)
            self.anim_edit_user_arrow.setEndValue(end_size_edit_user_arrow)
            self.anim_load_user_text.setEndValue(end_size_load_user_text)
            self.anim_edit_user_text.setEndValue(end_size_edit_user_text)
            self.anim_load_user.start()
            self.anim_edit_user.start()
            self.anim_load_user_arrow.start()
            self.anim_edit_user_arrow.start()
            self.anim_load_user_text.start()
            self.anim_edit_user_text.start()
            self.timer = QTimer(self.parent)
            self.timer.setSingleShot(True)
            self.timer.timeout.connect(self.hide_tests)
            self.timer.start(t)
            self.parent.ui.arrow_button.setIcon(QIcon(':/load_user_img/arrow(g).png'))

        else:
            self.parent.ui.load_user.show()
            self.parent.ui.edit_user.show()
            self.parent.ui.line_6.show()
            self.parent.ui.line_7.show()
            load_user_text.setStyleSheet(
                '''QPushButton{ background-color: #19493F;
                font-size: 14pt; border: none; }''')
            edit_user_text.setStyleSheet(
                '''QPushButton{ background-color: #19493F;
                font-size: 14pt; border: none; }''')
            start_size_edit_user_text = edit_user_text.geometry()
            end_size_edit_user_text = QRect(start_size_edit_user_text.x(),
                                           start_size_edit_user_text.y(),
                                           start_size_edit_user_text.width(),
                                           60)
            start_size_edit_user_arrow = edit_user_arrow.geometry()
            end_size_edit_user_arrow = QRect(start_size_edit_user_arrow.x(),
                                            start_size_edit_user_arrow.y(),
                                            start_size_edit_user_arrow.width(),
                                            60)
            start_size_load_user_text = load_user_text.geometry()
            end_size_load_user_text = QRect(start_size_load_user_text.x(),
                                      start_size_load_user_text.y(),
                                      start_size_load_user_text.width(),
                                      60)
            start_size_load_user_arrow = load_user_arrow.geometry()
            end_size_load_user_arrow = QRect(start_size_load_user_arrow.x(),
                                       start_size_load_user_arrow.y(),
                                       start_size_load_user_arrow.width(),
                                       60)

            self.anim_load_user = QPropertyAnimation(load_user, b"minimumSize")
            self.anim_edit_user = QPropertyAnimation(edit_user, b"minimumSize")
            self.anim_load_user_arrow = QPropertyAnimation(load_user_arrow, b"geometry")
            self.anim_edit_user_arrow = QPropertyAnimation(edit_user_arrow,
                                                          b"geometry")
            self.anim_load_user_text = QPropertyAnimation(load_user_text, b"geometry")
            self.anim_edit_user_text = QPropertyAnimation(edit_user_text,
                                                         b"geometry")

            self.anim_load_user.setDuration(t)
            self.anim_edit_user.setDuration(t)
            self.anim_load_user_arrow.setDuration(t)
            self.anim_edit_user_arrow.setDuration(t)
            self.anim_load_user_text.setDuration(t)
            self.anim_edit_user_text.setDuration(t)

            self.anim_load_user.setStartValue(QSize(0, 0))
            self.anim_edit_user.setStartValue(QSize(0, 0))
            self.anim_load_user_arrow.setStartValue(start_size_load_user_arrow)
            self.anim_edit_user_arrow.setStartValue(start_size_edit_user_arrow)
            self.anim_load_user_text.setStartValue(start_size_load_user_text)
            self.anim_edit_user_text.setStartValue(start_size_edit_user_text)

            self.anim_load_user.setEndValue(QSize(0, 60))
            self.anim_edit_user.setEndValue(QSize(0, 60))
            self.anim_load_user_arrow.setEndValue(end_size_load_user_arrow)
            self.anim_edit_user_arrow.setEndValue(end_size_edit_user_arrow)
            self.anim_load_user_text.setEndValue(end_size_load_user_text)
            self.anim_edit_user_text.setEndValue(end_size_edit_user_text)
            self.anim_load_user.start()
            self.anim_edit_user.start()
            self.anim_load_user_arrow.start()
            self.anim_edit_user_arrow.start()
            self.anim_load_user_text.start()
            self.anim_edit_user_text.start()
            self.parent.ui.arrow_button.setIcon(QIcon(':/load_user_img/down_arrow(g).png'))

    def hide_tests(self):
        self.parent.ui.load_user.hide()
        self.parent.ui.edit_user.hide()
        self.parent.ui.line_6.hide()
        self.parent.ui.line_7.hide()

    def hide(self):
        self.parent.ui.load_test.hide()
        self.parent.ui.results.hide()
        self.parent.ui.users.hide()
        self.parent.ui.line_4.hide()
        self.parent.ui.line_2.hide()
        self.parent.ui.line_5.hide()
        self.parent.ui.menu_button.setStyleSheet(
            '''QPushButton{ background-color: #19493F; border-radius: 25;
            background-image: url(:/load_user_img/menu.png); border: none;}''')
        self.parent.ui.frame_3.setStyleSheet(
            "QFrame{ background-color: #19493F; border: none; }")
        self.parent.ui.frame.setStyleSheet(
            "QFrame{ background-color: #19493F; border: none; }")
        self.parent.ui.groupBox.setStyleSheet(
            "QGroupBox { background-color: #19493F; border: none;}")

    def menu_button_clicked(self, t):
        group = self.parent.ui.groupBox
        if not self.parent.ui.load_test.isHidden():
            if not self.parent.ui.edit_user.isHidden():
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
            self.parent.ui.load_test.show()
            self.parent.ui.results.show()
            self.parent.ui.users.show()
            self.parent.ui.line_4.show()
            self.parent.ui.line_2.show()
            self.parent.ui.line_5.show()
            self.parent.ui.menu_button.setStyleSheet(
                '''QPushButton{ background-color: #197664;border-radius: 25;
                background-image: url(:/load_user_img/menu.png); border: none;}''')
            self.parent.ui.frame_3.setStyleSheet(
                "QFrame{ background-color: #197664; border: none; }")
            self.parent.ui.frame.setStyleSheet(
                "QFrame{ background-color: #197664; border: none; }")
            self.parent.ui.groupBox.setStyleSheet(
                '''QGroupBox { background-color: #197664;
                border: none; }''')
            self.parent.ui.load_test.setStyleSheet(
                "QFrame{ background-color: #197664; border: none; }")
            self.parent.ui.results.setStyleSheet(
                "QFrame{ background-color: #197664; border: none; }")
            self.parent.ui.users.setStyleSheet(
                "QFrame{ background-color: #197664; border: none; }")
            self.parent.ui.arrow_button.setStyleSheet(
                '''QPushButton{ background-color: #197664;
                border: none;}''')
            self.parent.ui.load_test_button.setStyleSheet(
                '''QPushButton{ background-color: #197664;
                font-size: 14pt; border: none;}''')
            self.parent.ui.results_button.setStyleSheet(
                '''QPushButton{ background-color: #197664;
                font-size: 14pt; border: none;}''')
            self.parent.ui.users_button.setStyleSheet(
                '''QPushButton{ background-color: #197664;
                font-size: 14pt; border: none;}''')
