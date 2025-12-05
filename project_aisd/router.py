from new_tests import NewTests
from lk import Lk
from completed_tests import CompletedTests
from test import Test
from animation_user import AnimationUser
from animation_hr import AnimationHR
from test_watch import TestWatch
from theory import Theory
from load_user import LoadUser
from load_test import LoadTest
from edit_user import EditUser

class Router:
    def go_to_new_tests(self, info):
        return NewTests(info)
    def go_to_lk(self, info):
        return Lk(info)
    def go_to_completed_tests(self, info):
        return CompletedTests(info)
    def go_to_test_theory(self, info, t_info):
        return Theory(info, t_info)
    def go_to_test(self, info, t_info):
        return Test(info, t_info)
    def go_to_test_watch(self, info, t_info, t_done_info):
        return TestWatch(info, t_info, t_done_info)
    def go_to_load_user(self, info):
        return LoadUser(info)
    def go_to_load_test(self, info):
        return LoadTest(info)
    def go_to_edit_user(self, info):
            return EditUser(info)
    def animation_user(self, parent):
        return AnimationUser(parent)
    def animation_hr(self, parent):
        return AnimationHR(parent)

