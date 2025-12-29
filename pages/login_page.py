class LoginPage:
    def __init__(self, sb):
        self.sb = sb

    def login(self, email, password, remember=False):
        self.sb.type('[data-testid="email"]', email)
        self.sb.type('[data-testid="password"]', password)
        if remember:
            self.sb.click('[data-testid="remember"]')
        self.sb.click('[data-testid="login"]')
