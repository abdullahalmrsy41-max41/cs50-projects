import time
from selenium import webdriver
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
driver = webdriver.Edge()
driver.get("https://www.vezeeta.com/")
driver.maximize_window()

driver.implicitly_wait(10)
webelement = driver.find_element(By.ID, "Header_button_link_انضم الان--false")
webelement.click()
driver.get("https://www.vezeeta.com/ar/Account/SignUp")
webelement2 = driver.find_element(By.XPATH, "//*[@id='formik-input__input--fullName']")
webelement2.send_keys("Example Name")
webelement3 = driver.find_element(By.XPATH, "//*[@id='formik-form__radio-button--male--selector']")
webelement3.click()
# webelement4 = driver.find_element(By.XPATH, "//*[@id='formik-input__input--password']")
# webelement4.send_keys("examplepassword")
print(webelement3.is_selected())
print(webelement3.is_displayed())
driver.quit()
