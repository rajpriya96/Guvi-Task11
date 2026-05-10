import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture(scope= "function")
def get_driver():
    #option = Options()
    #option.add_argument("--start-maximized")
    driver = webdriver.Chrome()
    driver.get("https://www.guvi.in/")
    driver.maximize_window()
    yield driver
    driver.quit()