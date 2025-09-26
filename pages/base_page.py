from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time
from selenium.common.exceptions import NoSuchElementException

class CreateAccountPage:
    # CREATE LOCATORS
    CA_ADD_BUTTON = (By.XPATH, "//button[normalize-space()='Add']")
    CA_USER_ROLE_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[1]")
    CA_SELECT_ADMIN_TEXT = (By.XPATH, "//div[@role='listbox']//span[text()='Admin']")
    CA_STATUS_DROPDOWN = (By.XPATH, "(//div[@class='oxd-select-text-input'])[2]")
    CA_SELECT_ENABLED_TEXT = (By.XPATH, "//div[@role='listbox']//span[text()='Enabled']")
    CA_EMPLOYEE_HINT_NAME = (By.XPATH, "//div[@role='listbox']//div[@role='option'][1]")
    CA_EMPLOYEE_INPUT = (By.CSS_SELECTOR, "input[placeholder='Type for hints...']")
    CA_USERNAME_INPUT = (By.XPATH, "//label[text()='Username']/following::input[1]")
    CA_PASSWORD_INPUT = (By.XPATH, "//label[text()='Password']/following::input[1]")
    CA_CONFIRM_PASSWORD_INPUT = (By.XPATH, "//label[text()='Confirm Password']/following::input[1]")
    CA_CLICK_SAVE_BUTTON = (By.XPATH, "//button[normalize-space()='Save']")
    CA_USERNAME_TEXT = (By.CSS_SELECTOR, "div[data-v-6c07a142]")
    SEARCH_BUTTON = (By.XPATH, "//button[normalize-space()='Search']")
    SEARCH_USERNAME_FIELD = (By.CSS_SELECTOR, "input.oxd-input.oxd-input--active:not([placeholder='Search'])")

    # Error Messages
    ERROR_MESSAGE_5_CHARS = (By.XPATH, "//span[text()='Should be at least 5 characters']")
    ERROR_MESSAGE_40_CHARS = (By.XPATH, "//span[normalize-space()='Should not exceed 40 characters']")
    ERROR_MESSAGE_REQUIRED = (By.XPATH, "//span[normalize-space()='Required']")
    ERROR_MESSAGE_PASSWORD_LESS_7 = (By.XPATH, "//span[normalize-space()='Should have at least 7 characters']")
    ERROR_MESSAGE_PASSWORD_1_NUMBER = (By.XPATH, "//span[normalize-space()='Your password must contain minimum 1 number']")
    ERROR_MESSAGE_PASSWORD_OVER_64 = (By.XPATH, "//span[normalize-space()='Should not exceed 64 characters']")
    ERROR_MESSAGE_PASSWORD_MISMATCH = (By.XPATH, "//span[normalize-space()='Passwords do not match']")

    # PASSWORD VALIDATION
    CREATE_ACCOUNT_PASSWORD_VERY_WEAK = (By.XPATH, "//span[normalize-space()='Very Weak']")
    CREATE_ACCOUNT_PASSWORD_WEAK = (By.XPATH, "//span[normalize-space()='Weak']")
    CREATE_ACCOUNT_PASSWORD_STRONGEST = (By.CSS_SELECTOR, "span.orangehrm-password-chip.--strength-strongest")
    CREATE_ACCOUNT_PASSWORD_BETTER = (By.CSS_SELECTOR, "span.orangehrm-password-chip.--strength-better")
    CREATE_ACCOUNT_PASSWORD_STRONG = (By.CSS_SELECTOR, "span.orangehrm-password-chip.--strength-strong")

    # UPDATE LOCATORS
    UPDATE_BUTTON = (By.XPATH, "//button[i[contains(@class,'bi-pencil-fill')]]")
    UPDATE_PASSWORD_CHECKBOX = (By.CSS_SELECTOR, "span.oxd-checkbox-input")
    UPDATE_PASSWORD_FIELD = (By.XPATH, "(//input[@type='password'])[1]")  # First password input
    UPDATE_CONFIRM_PASSWORD_FIELD = (By.XPATH, "(//input[@type='password'])[2]")
    UPDATE_SAVE_BUTTON = (By.CSS_SELECTOR, "button.oxd-button.oxd-button--secondary.orangehrm-left-space")
    UPDATE_USERNAME_FIELD = (By.XPATH, "//div[@data-v-957b4417]//input[@class='oxd-input oxd-input--active']")
    UPDATED_USERNAME_FIELD = (By.XPATH, "(//input[contains(@class,'oxd-input')])[1]")
    MENU_BUTTON = (By.CLASS_NAME, "oxd-main-menu-button")

    # DELETE LOCATORS
    DELETE_BUTTON = (By.CSS_SELECTOR, "button.oxd-icon-button.oxd-table-cell-action-space")
    CONFIRM_DELETE_BUTTON = (By.CSS_SELECTOR, "button.oxd-button.oxd-button--label-danger i.bi-trash")
    ADMIN_LISTS = (By.CSS_SELECTOR, "div.oxd-table-body div.oxd-table-card")
    DELETE_CHECKBOX = (By.XPATH, "//span[contains(@class, 'oxd-checkbox-input')]")
    DELETE_SELECTED_BUTTON = (By.CSS_SELECTOR, "button.oxd-button--label-danger.orangehrm-horizontal-margin")
    CANCEL_DELETE_BUTTON = (By.XPATH, "//button[normalize-space()='No, Cancel']")


    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    """ Create Account """
    def click_add_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_ADD_BUTTON))
        btn.click()

    def click_user_role(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_USER_ROLE_DROPDOWN))
        btn.click()

    def select_add_admin_text(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_SELECT_ADMIN_TEXT))
        btn.click()

    def click_status_dropdown(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_STATUS_DROPDOWN))
        btn.click()

    def select_status_enabled_text(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_SELECT_ENABLED_TEXT))
        btn.click()

    def enter_employee_hints(self):
        name = self.wait.until(EC.element_to_be_clickable(self.CA_EMPLOYEE_INPUT))
        name.send_keys("Jo")

    def click_employee_hints(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_EMPLOYEE_HINT_NAME))
        btn.click()

    def enter_created_username(self, username):
        name = self.wait.until(EC.element_to_be_clickable(self.CA_USERNAME_INPUT))
        name.clear()
        name.send_keys(username)

    def enter_created_password(self, password):
        name = self.wait.until(EC.element_to_be_clickable(self.CA_PASSWORD_INPUT))
        name.send_keys(password)

    def enter_created_confirm_password(self, confirm_password):
        name = self.wait.until(EC.element_to_be_clickable(self.CA_CONFIRM_PASSWORD_INPUT))
        name.send_keys(confirm_password)

    def click_save_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CA_CLICK_SAVE_BUTTON))
        btn.click()

    def click_search_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.SEARCH_BUTTON))
        btn.click()

    def enter_account_username(self, username):
        elem = self.wait.until(EC.element_to_be_clickable(self.SEARCH_USERNAME_FIELD))
        elem.click()
        elem.send_keys(username)

    def select_the_dropdowns(self):
        self.click_add_button()
        self.click_user_role()
        self.select_add_admin_text()
        time.sleep(1)
        self.click_status_dropdown()
        self.select_status_enabled_text()

    def fill_out_form(self, username, password,confirm_password):
        self.select_the_dropdowns()
        self.enter_employee_hints()
        time.sleep(3)
        self.click_employee_hints()
        self.enter_created_username(username)
        self.enter_created_password(password)
        self.enter_created_confirm_password(confirm_password)
        self.click_save_button()
        time.sleep(1)
        self.click_search_button()

    def fill_out_form_for_input_verification(self, username, password,confirm_password):
        self.select_the_dropdowns()
        self.enter_employee_hints()
        time.sleep(3)
        self.click_employee_hints()
        self.enter_created_username(username)
        self.enter_created_password(password)
        self.enter_created_confirm_password(confirm_password)


    def fill_out_form_for_long_chars(self, username, password, confirm_password):
        self.select_the_dropdowns()
        self.enter_employee_hints()
        time.sleep(3)
        self.click_employee_hints()
        self.enter_created_username(username)
        self.enter_created_password(password)
        self.enter_created_confirm_password(confirm_password)
        self.click_save_button()
        time.sleep(1)

    def search_for_the_username(self, username):
        time.sleep(3)
        self.click_menu_button()
        self.enter_account_username(username)
        time.sleep(3)
        self.click_search_button()

    def verify_password_strength_weak(self):
        text = self.wait.until(EC.visibility_of_element_located(self.CREATE_ACCOUNT_PASSWORD_WEAK))
        text.is_displayed()
        return True

    def verify_password_strength_very_weak(self):
        text = self.wait.until(EC.visibility_of_element_located(self.CREATE_ACCOUNT_PASSWORD_VERY_WEAK))
        text.is_displayed()
        return True

    def verify_password_strength_strong(self):
        text = self.wait.until(EC.visibility_of_element_located(self.CREATE_ACCOUNT_PASSWORD_STRONG))
        text.is_displayed()
        return True

    def verify_password_strength_better(self):
        text = self.wait.until(EC.visibility_of_element_located(self.CREATE_ACCOUNT_PASSWORD_BETTER))
        text.is_displayed()
        return True

    def verify_password_strength_strongest(self):
        text = self.wait.until(EC.visibility_of_element_located(self.CREATE_ACCOUNT_PASSWORD_STRONGEST))
        text.is_displayed()
        return True

    """ assertion function """
    def assert_username_visible_by_xpath(self, username: str) -> bool:

        try:
            # Create XPath locator for the specific username
            username_locator = f"//div[@class='oxd-table-cell oxd-padding-cell']//div[text()='{username}']"

            # Find the element and assert it's displayed
            wait = WebDriverWait(self.driver, 10)
            username_element = wait.until(EC.presence_of_element_located((By.XPATH, username_locator)))
            assert username_element.is_displayed(), f"Username '{username}' found but not visible"

            return True

        except NoSuchElementException:
            raise AssertionError(f"Username '{username}' not found in the table")
        except Exception as e:
            raise AssertionError(f"Failed to verify username visibility: {str(e)}")

    """ UPDATE ACCOUNT """

    def click_menu_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.MENU_BUTTON))
        btn.click()

    def click_update_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.UPDATE_BUTTON))
        btn.click()

        """ input field behaves differently when not using js scripts"""
    def enter_updated_username_input(self, username):
        inp = self.wait.until(EC.element_to_be_clickable(self.UPDATE_USERNAME_FIELD))
        self.driver.execute_script("""
                arguments[0].value = '';
                arguments[0].dispatchEvent(new Event('input', { bubbles: true }));
                arguments[0].dispatchEvent(new Event('change', { bubbles: true }));
            """, inp)

        print("Before typing:", inp.get_attribute("value"))
        inp.send_keys(username)
        print("After typing:", inp.get_attribute("value"))



    def click_save_button_to_update(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.UPDATE_SAVE_BUTTON))
        btn.click()

    def update_the_created_account(self, username):
        self.click_update_button()
        self.enter_updated_username_input(username)
        self.click_save_button_to_update()

    def click_password_checkbox(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.UPDATE_PASSWORD_CHECKBOX))
        btn.click()

    def enter_new_password_input(self, password):
        text = self.wait.until(EC.presence_of_element_located(self.UPDATE_PASSWORD_FIELD))
        text.send_keys(password)

    def enter_confirm_new_password_input(self, password):
        text = self.wait.until(EC.presence_of_element_located(self.UPDATE_CONFIRM_PASSWORD_FIELD))
        text.send_keys(password)

    def update_a_new_password(self, new_password, confirm_password):
        self.click_update_button()
        self.click_password_checkbox()
        time.sleep(2)
        self.enter_new_password_input(new_password)
        self.enter_confirm_new_password_input(confirm_password)
        time.sleep(2)



    """ DELETE ACCOUNT """
    def click_delete_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.DELETE_BUTTON))
        btn.click()

    def click_confirm_delete_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CONFIRM_DELETE_BUTTON))
        btn.click()

    def get_container_count(self):
        containers = self.driver.find_elements(*self.ADMIN_LISTS)
        return len(containers)

    def click_checkboxes(self, start=2, count=3):

        # wait until at least one checkbox is present
        # self.wait.until(lambda d: len(d.find_elements(*self.DELETE_CHECKBOX)) > start)

        checkboxes = self.driver.find_elements(*self.DELETE_CHECKBOX)

        # Ensure we don’t go out of range
        end = min(start + count, len(checkboxes))

        for i in range(start, end):  # <-- starts at 1, skipping 0
            self.wait.until(EC.element_to_be_clickable(checkboxes[i]))
            if not checkboxes[i].is_selected():
                self.driver.execute_script("arguments[0].scrollIntoView(true);", checkboxes[i])
                self.driver.execute_script("arguments[0].click();", checkboxes[i])

    def click_the_delete_selected_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.DELETE_SELECTED_BUTTON))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", btn)
        # scroll a little extra to avoid header overlap
        self.driver.execute_script("window.scrollBy(0, -150);")
        self.wait.until(EC.element_to_be_clickable(self.DELETE_SELECTED_BUTTON))
        btn.click()


    def click_the_cancel_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.CANCEL_DELETE_BUTTON))
        btn.click()


    """ ERROR MESSAGES """

    # ERROR MESSAGES
    def error_message_should_be_5_characters(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_5_CHARS))
        text.is_displayed()
        return True

    def error_message_should_be_less_than_40_characters(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_40_CHARS))
        text.is_displayed()
        return True

    def error_message_required(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_REQUIRED))
        text.is_displayed()
        return True

    def error_message_password_less_than_7_chars(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_PASSWORD_LESS_7))
        text.is_displayed()
        return True

    def error_message_password_more_than_64_chars(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_PASSWORD_OVER_64))
        text.is_displayed()
        return True

    def error_message_password_must_contain_1_num(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_PASSWORD_1_NUMBER))
        text.is_displayed()
        return True

    def error_message_password_mismatch(self):
        text = self.wait.until(EC.visibility_of_element_located(self.ERROR_MESSAGE_PASSWORD_MISMATCH))
        text.is_displayed()
        return True