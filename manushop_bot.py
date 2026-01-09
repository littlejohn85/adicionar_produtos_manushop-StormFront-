from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def cadastrar_produto(driver, dados):
    wait = WebDriverWait(driver, 60)

    print("🔎 Aguardando dashboard carregar...")
    wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))
    time.sleep(5)

    # ✅ MESMO XPATH DO TESTE FUNCIONAL
    botao_novo_produto = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//button[.//span[contains(text(),'Novo Produto')] or contains(., 'Novo Produto')]"
        ))
    )

    botao_novo_produto.click()
    print("✅ Modal aberto")

    # 🖼️ Imagem
    campo_imagem = wait.until(
        EC.presence_of_element_located((
            By.XPATH,
            "//input[@placeholder='URL da imagem']"
        ))
    )
    campo_imagem.clear()
    campo_imagem.send_keys(dados["imagens"][0])
    print("🖼️ Imagem adicionada")

    # Campos
    wait.until(EC.presence_of_element_located((By.ID, "title")))

    driver.find_element(By.ID, "title").clear()
    driver.find_element(By.ID, "title").send_keys(dados["titulo"])

    driver.find_element(By.ID, "description").clear()
    driver.find_element(By.ID, "description").send_keys(dados["descricao"])

    # =========================
    # PREÇO ORIGINAL (RISCADO)
    # =========================
    campo_preco_original = driver.find_element(By.ID, "originalPrice")
    campo_preco_original.clear()
    campo_preco_original.send_keys(f"{dados['preco_original']:.2f}")

    # =========================
    # PREÇO ATUAL (PROMOÇÃO)
    # =========================
    campo_preco = driver.find_element(By.ID, "price")
    campo_preco.clear()
    campo_preco.send_keys(f"{dados['preco']:.2f}")

    driver.find_element(By.ID, "affiliateLink").clear()
    driver.find_element(By.ID, "affiliateLink").send_keys(dados["link"])

    print("✍️ Campos preenchidos")

    # Botão final
    botao_salvar = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//button[contains(., 'Adicionar Produto')]"
        ))
    )
    botao_salvar.click()

    print("🚀 Produto enviado!")
