import pytest
from seleniumbase import BaseCase

@pytest.fixture(autouse=True)
def sb_fixture():
    # SeleniumBase BaseCase handles setup/teardown automatically
    yield
