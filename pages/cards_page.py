class CardsPage:
    def __init__(self, sb):
        self.sb = sb

    def create_card(self, title):
        self.sb.type('[data-testid="card-title"]', title)
        self.sb.click('[data-testid="add-card"]')

    def move_card(self, title, column):
        self.sb.drag_and_drop(
            f'text={title}',
            f'[data-testid="{column}"]'
        )
