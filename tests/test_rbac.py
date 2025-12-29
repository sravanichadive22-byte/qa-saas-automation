from seleniumbase import BaseCase

class TestRBAC(BaseCase):
    def test_viewer_cannot_create_board(self):
        self.open("https://app-url/login")
        self.type('[data-testid="email"]', 'viewer@test.com')
        self.type('[data-testid="password"]', 'password123')
        self.click('[data-testid="login"]')
        self.assert_element_not_visible('[data-testid="new-board"]')
