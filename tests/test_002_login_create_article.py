from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_create_new_article import ArticlePage

def test_login_create_article(driver):
    email="user1@test.com"
    password="password123"

    login = ArticlePage(driver)
    login.create_new_article(email, password, "Selenium Pratice", "Article Creation", "This is a test article created using Selenium.", "testing, selenium")
    driver.find_element(By.XPATH, "//button[@type='button']").click()
    wait = WebDriverWait(driver, 10)