import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pages.Login_page
from pages.Login_page.login_page import LoginPage
import conftest





class TestLogin:

    @pytest.mark.parametrize("username, password", [("standard_user", "secret_sauce"), ("locked_out_user","secret_sauce" )])
    def test_login(self, driver, username, password):
        login = LoginPage(driver)
        login.open()
        login.submit(username, password)
        assert login.is_logged_in()


    def test_wrongcode(self, driver):
      login = LoginPage(driver)
      login.open()
      login.wrongcred()
      assert login.is_error_displayed()