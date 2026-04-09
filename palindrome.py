import time 
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pyttsx3
engine = pyttsx3.init()
driver = webdriver.Chrome()
driver.get("https://college-management-system-t4bz.onrender.com")
driver.maximize_window()
title = driver.execute_script("return document.title")
print(f"Title name : {title}")
time.sleep(2)

email_box = driver.find_element(By.XPATH, "//input[@type = 'email']")
password_box = driver.find_element(By.XPATH, "//input[@type = 'password']")



email_val = 'admin@gmail.com'
pass_val = 'admin'
for char in email_val:
    email_box.send_keys(char)
    time.sleep(.1)

for char in pass_val:
    password_box.send_keys(char)
    time.sleep(0.1)


time.sleep(3)

# login_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Login')]")
# login_button.click()
script = '<div style="border-radius:20px; background: rgba(255,255,255,0.3); padding:20px;' \
'height:200px; width:200px; color:red; letter-spacing:3px;"> YOU ARE HACKED!' \
'<button onclick= "alert("you are hacked")">close</button></div>' \
'<script>button.addEventListener("click", () => {' \
'alert("button clicked")})</script>'
driver.execute_script(f"document.querySelector('body').innerHTML = `{script}`")
time.sleep(2)

input('Click enter to exit')

driver.close()
