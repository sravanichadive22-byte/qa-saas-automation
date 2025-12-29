class BoardsPage:
    def __init__(self, sb):
        self.sb = sb

    def create_board(self, name):
        self.sb.click('[data-testid="new-board"]')
        self.sb.type('[data-testid="board-name"]', name)
        self.sb.click('[data-testid="save-board"]')

    def rename_board(self, old, new):
        self.sb.click(f'text={old}')
        self.sb.click('[data-testid="rename-board"]')
        self.sb.type('[data-testid="board-name"]', new)
        self.sb.click('[data-testid="save-board"]')

    def archive_board(self, name):
        self.sb.click(f'text={name}')
        self.sb.click('[data-testid="archive-board"]')
