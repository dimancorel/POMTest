from pages.base_page import BasePage
from pages.locators import LoginPageLocators
import time

class LoginPage(BasePage):
    def should_be_login_page(self):
        assert self.is_word_in_url("login"), \
            f"'login' not found in URL: {self.browser.current_url}"

    def should_be_login_form(self):
        self.is_element_present(*LoginPageLocators.LOGIN_FORM), "Login link is not presented"
        assert True

    def should_be_register_form(self):
        self.is_element_present(*LoginPageLocators.REGISTER_FORM), "Login link is not presented"
        assert True

    def register_new_user(self, email, password):
        button = self.browser.find_element(*LoginPageLocators.REGISTER_BUTTON)
        mail_element = self.browser.find_element(*LoginPageLocators.MAIL_INPUT)
        password1_element = self.browser.find_element(*LoginPageLocators.PASSWORD1_INPUT)
        password2_element = self.browser.find_element(*LoginPageLocators.PASSWORD2_INPUT)
        mail_element.send_keys(email)
        password1_element.send_keys(password)
        password2_element.send_keys(password)
        button.click()

