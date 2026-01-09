from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def cadastrar_produto(driver, dados):
    wait = WebDriverWait(driver, 40)

    print("🔎 Aguardando dashboard carregar...")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(3)

    # ✅ MESMO XPATH DO TESTE QUE FUNCIONA
    botao_novo_produto = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//button[.//span[contains(text(),'Novo Produto')] or contains(., 'Novo Produto')]"
        ))
    )

    botao_novo_produto.click()
    print("✅ Modal aberto")

    # 🖼️ IMAGEM (URL)
    campo_imagem = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            "//input[@placeholder='URL da imagem']"
        ))
    )

    campo_imagem.clear()
    campo_imagem.send_keys(dados["imagens"][0])
    print("🖼️ Imagem adicionada")

    # aguarda campos
    wait.until(EC.presence_of_element_located((By.ID, "title")))

    # ✍️ campos
    driver.find_element(By.ID, "title").clear()
    driver.find_element(By.ID, "title").send_keys(dados["titulo"])

    driver.find_element(By.ID, "description").clear()
    driver.find_element(By.ID, "description").send_keys(dados["descricao"])

    driver.find_element(By.ID, "price").clear()
    driver.find_element(By.ID, "price").send_keys(dados["preco"])

    driver.find_element(By.ID, "affiliateLink").clear()
    driver.find_element(By.ID, "affiliateLink").send_keys(dados["link"])

    print("✍️ Campos preenchidos")

    # 🚀 BOTÃO FINAL (igual ao teste)
    botao_salvar = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//button[contains(., 'Adicionar Produto')]"
        ))
    )

    botao_salvar.click()
    print("🚀 Produto enviado!")
