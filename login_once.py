from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
import pickle

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
driver.get("https://manushop2026.lovable.app/dashboard")

print("➡️ Faça login MANUALMENTE agora (60s)...")
time.sleep(60)

pickle.dump(driver.get_cookies(), open("cookies.pkl", "wb"))
print("✅ Cookies salvos com sucesso")

driver.quit()
