import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://demo.realworld.show/"
        self.wait = WebDriverWait(self.driver, 10)

    def sign_up(self, username, email, password):
        self.driver.get(self.url)
        self.driver.find_element(By.XPATH, "//a[@href='/register']").click()
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Username']"))).send_keys(username)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Email']").send_keys(email)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys(password)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()

    def login(self, email, password):
        self.driver.get(self.url)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Email']").send_keys(email)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys(password)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
