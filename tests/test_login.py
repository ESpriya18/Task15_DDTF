import pytest
from datetime import datetime

from utilities.config import BASE_URL
from utilities.excel_utils import ExcelUtils
from pages.login_page import LoginPage


class TestLogin:

    @pytest.mark.parametrize(
        "row",
        range(2, ExcelUtils.get_row_count() + 1)
    )
    def test_login(self, setup, row):

        driver = setup

        driver.get(BASE_URL)

        login_page = LoginPage(driver)

        username = ExcelUtils.read_data(row, 2).strip()
        password = ExcelUtils.read_data(row, 3).strip()
        expected = ExcelUtils.read_data(row, 4).strip()

        print(f"\nExecuting Row: {row}")
        print(f"Username: {username}")
        print(f"Expected: {expected}")

        login_page.enter_username(username)
        login_page.enter_password(password)
        login_page.click_login()

        login_status = login_page.is_login_successful()

        if login_status and expected == "PASS":

            ExcelUtils.write_result(row, "PASS")

            login_page.logout()

            assert True

        elif not login_status and expected == "FAIL":

            ExcelUtils.write_result(row, "PASS")

            assert True

        else:

            ExcelUtils.write_result(row, "FAIL")

            timestamp = datetime.now().strftime(
                "%Y%m%d_%H%M%S"
            )

            screenshot_path = (
                f"screenshots/{username}_{timestamp}.png"
            )

            driver.save_screenshot(screenshot_path)

            assert False, (
                f"Test failed for user {username}"
            )