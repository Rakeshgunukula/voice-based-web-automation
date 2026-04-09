import time
import pyttsx3
import sys
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()

print("========================================")
trigger = input("Type to automate to see magic: ").lower()

if trigger == "automate":
    product_name = "iphone 16 pro max" 
    print(f"Success! Starting automation for {product_name}...")
    speak("Automation started. Opening browser now.")
    
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://www.flipkart.com")
    time.sleep(2)
    speak("Welcome to Flipkart...")

    try:
        close_btn = driver.find_element(By.XPATH, "//span[contains(text(),'✕')]")
        speak("close the login form..")
        close_btn.click()
    except:
        pass
    time.sleep(1)

    search_box = driver.find_element(By.NAME, "q")

    speak(f"Search for {product_name}")

    for char in product_name:
        search_box.send_keys(char)
        time.sleep(0.1) 

    search_box.send_keys(Keys.ENTER)

    print("Scrolling through results...")
    start_time = time.time()
    while (time.time() - start_time) < 4:
        speak("Scroll the website...")
        driver.execute_script("window.scrollBy({top:700, behavior:'smooth'});")
        time.sleep(1)

    print("Automation Completed!")
    speak("Automation Completed, closing the browser...")
    
    driver.quit()

else:
    print("Invalid command..")
    speak("Invalid command. Please try again.")

