from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Caminho do ChromeDriver
chrome_driver_path = r"C:\chromedriver\chromedriver.exe"

options = Options()
options.add_argument(r"user-data-dir=C:\Users\gessi\AppData\Local\Google\Chrome\User Data")
options.add_argument(r"profile-directory=Profile 5")

options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# Iniciar driver
service = Service(chrome_driver_path)
driver = webdriver.Chrome(service=service, options=options)

# Abrir Mercado Livre já logado
driver.get("https://www.mercadolivre.com.br/pampa/profile")
