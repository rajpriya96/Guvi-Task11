import time

from selenium import webdriver
from selenium.webdriver.common.by import By

Base_URL = "https://www.guvi.in/"
Login_URL = "https://www.guvi.in/sign-in/"
def test_guvi_webpage_task(get_driver):
    driver = get_driver

    driver.find_element(By.XPATH, "(//button[@id='login-btn' and text()='Login'])[1]").click()
    time.sleep(3)
    expected = driver.find_element(By.XPATH, "//h2[text() = 'Login']").text
    print("Text: ", expected)
    assert "Login" in expected
def test_username_password_visible(get_driver):
    driver = get_driver
    driver.get(Login_URL)
    #Username Textbox
    time.sleep(3)
    username = driver.find_element(By.XPATH, "//input[@id='email']")
    username.send_keys("dharshinipriya601@gmail.com")
    time.sleep(3)

    #Password Textbox
    password = driver.find_element(By.XPATH, "//input[@id='password']")
    password.send_keys("Iampriya#3111")
    time.sleep(3)
    #Validate Displayed
    assert username.is_displayed()
    assert password.is_displayed()
    #Validate Enabled
    assert username.is_enabled()
    assert password.is_enabled()
def test_valid_login(get_driver):
    driver = get_driver
    driver.get(Login_URL)
    time.sleep(3)
    driver.find_element(By.ID, "email").send_keys("dharshinipriya601@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Iampriya#3111")
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)
    #validate profile image is displayed
    driver.find_element(By.XPATH, "//div [contains(@class, 'flex-row')]//*[@*[name()='q:id']='2n']").click()
    elements= driver.find_element(By.ID, "signout")
    assert elements.is_displayed()
def test_invalid_login(get_driver):
    driver = get_driver
    driver.get(Login_URL)
    driver.find_element(By.ID, "email").send_keys("dharshinipriya60@gmail.com")
    time.sleep(3)
    message = driver.find_element(By.XPATH,"//div[contains(text(),'Oh! No profile exists with this Email ID.')]")
    print(message.text)
    assert "Oh! No profile exists with this Email ID." in message.text
    driver.find_element(By.ID, "password").send_keys("Iampriya#311")
    driver.find_element(By.ID, "login-btn").click()
    time.sleep(3)
    error= driver.find_element(By.XPATH, "(//div[@class='invalid-feedback' and text()='Incorrect Email or Password'])[1]")
    print(error.text)
    assert "Incorrect Email or Password" in error.text

