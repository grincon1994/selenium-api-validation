from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login import LoginPage
from selenium.webdriver.common.alert import Alert

def test_register_new_user(driver):
    username = "user1"
    login_page = LoginPage(driver)
    login_page.sign_up(f"{username}", f"{username}@test.com", "password123")    
    wait = WebDriverWait(driver, 10)
    profile_link = wait.until(EC.visibility_of_element_located((By.XPATH, f"//a[@href='/profile/{username}']")))
    try:
        alert = Alert(driver)
        alert.dismiss()
    except:
        pass
    assert profile_link.is_displayed()

    