from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ArticlePage:

    def __init__(self, driver):
        self.driver = driver
        self.url = "https://demo.realworld.show/login"
        self.wait = WebDriverWait(self.driver, 10)

    def create_new_article(self, email, password, article_title, article_about, article_body, article_tags):
        self.driver.get(self.url)
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Email']"))).send_keys(email)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Password']").send_keys(password)
        self.driver.find_element(By.XPATH, "//button[@type='submit']").click()
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//a[@href='/editor']"))).click()
        self.wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Article Title']"))).send_keys(article_title)
        self.driver.find_element(By.XPATH, "//input[@placeholder=\"What's this article about?\"]").send_keys(article_about)
        self.driver.find_element(By.XPATH, "//textarea[@placeholder='Write your article (in markdown)']").send_keys(article_body)
        self.driver.find_element(By.XPATH, "//input[@placeholder='Enter tags']").send_keys(article_tags)
        self.driver.find_element(By.XPATH, "//button[@type='button' and text()='Publish Article']").click()
