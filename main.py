from selenium import webdriver
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.firefox import GeckoDriverManager
import time

service = Service(GeckoDriverManager().install())
driver = webdriver.Firefox(service=service)

driver.get("https://ce.olx.com.br/fortaleza-e-regiao/imoveis")

time.sleep(5)

anuncios = driver.find_elements(By.CSS_SELECTOR, "a[data-ds-component='DS-AdCard']")

for a in anuncios:
    titulo = a.get_attribute("title")
    link = a.get_attribute("href")
    try:
        preco = a.find_element(By.CSS_SELECTOR, "h3").text
    except:
        preco = "Sem preço"
    print(titulo, preco)
    print(link)
    print("-" * 40)

driver.quit()
