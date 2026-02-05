from selenium.webdriver.common.by import By

class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    email = (By.ID, "email")
    password = (By.ID, "password")
    login_button = (By.XPATH, "//button[@type='submit']")

    def enter_email(self, email):
        self.driver.find_element(*self.email).clear()
        self.driver.find_element(*self.email).send_keys(email)

    def enter_password(self, password):
        self.driver.find_element(*self.password).clear()
        self.driver.find_element(*self.password).send_keys(password)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    def login(self, email, password):
        self.enter_email(email)
        self.enter_password(password)
        self.click_login()
