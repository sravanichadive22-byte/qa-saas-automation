from seleniumbase import BaseCase
from pages.cards_page import CardsPage

class TestCards(BaseCase):
    def test_drag_and_drop_card(self):
        cards = CardsPage(self)
        cards.create_card("Task 1")
        cards.move_card("Task 1", "in-progress")
        self.assert_element("text=Task 1")
