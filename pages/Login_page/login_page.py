import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import conftest
from pages.Login_page.base_page import BasePage


class LoginPage(BasePage):



    def open(self):
        self.driver.get("https://www.saucedemo.com/")

    def submit(self, username, password):
        self.driver.find_element(By.ID, "user-name").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.ID, "login-button").click()



    def is_logged_in(self):
      return "inventory" in self.driver.current_url


    def wrongcred(self):
        self.driver.find_element(By.ID, "user-name").send_keys("wrong")
        self.driver.find_element(By.ID, "password").send_keys("wrnng")
        self.driver.find_element(By.ID, "login-button").click()

    def is_error_displayed(self):
      error1=self.driver.find_element(By.CLASS_NAME, "error-button")
      return error1



