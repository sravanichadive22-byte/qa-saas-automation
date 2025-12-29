from seleniumbase import BaseCase
from pages.boards_page import BoardsPage

class TestBoards(BaseCase):
    def test_create_rename_archive_board(self):
        boards = BoardsPage(self)
        boards.create_board("Sprint Plan")
        boards.rename_board("Sprint Plan", "Sprint Plan v2")
        boards.archive_board("Sprint Plan v2")
        self.assert_text_not_visible("Sprint Plan v2")
