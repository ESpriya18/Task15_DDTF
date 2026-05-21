import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pytest_html import extras


@pytest.fixture
def setup():

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:

        driver = item.funcargs["setup"]
        screenshot_path = (f"screenshots/{item.name}.png")
        driver.save_screenshot(screenshot_path)
        extra.append(extras.image(screenshot_path))

    report.extra = extra