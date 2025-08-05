from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

# Buka halaman Simple Form Demo
driver.get("https://www.lambdatest.com/selenium-playground/simple-form-demo")
time.sleep(2)

# Tutup popup jika muncul
try:
	popup_close = driver.find_element(By.ID, "exit_popup_close")
	popup_close.click()
except:
	pass

# ========== Single Input Field ==========
message_input = driver.find_element(By.ID, "user-message")
message_input.send_keys("Halo Farras Naufal")

show_message_button = driver.find_element(By.ID, "showInput")
show_message_button.click()
time.sleep(1)

result_text = driver.find_element(By.ID, "message").text
print("Hasil pesan:", result_text)

# ========== Two Input Fields ==========
sum1_input = driver.find_element(By.ID, "sum1")
sum2_input = driver.find_element(By.ID, "sum2")

sum1_input.send_keys("10")
sum2_input.send_keys("20")

get_total_button = driver.find_element(By.XPATH, "//button[text()='Get Sum']")
get_total_button.click()
time.sleep(1)

result_total = driver.find_element(By.ID, "addmessage").text
print("Hasil penjumlahan:", result_total)

# Tunggu beberapa detik untuk melihat hasil
time.sleep(15)
driver.quit()