from seleniumbase import BaseCase
from pages.login_page import LoginPage

class TestLogin(BaseCase):
    def test_remember_me_session(self):
        self.open("https://app-url/login")
        login = LoginPage(self)
        login.login("member@test.com", "password123", remember=True)
        self.refresh()
        self.assert_element('[data-testid="boards-page"]')
