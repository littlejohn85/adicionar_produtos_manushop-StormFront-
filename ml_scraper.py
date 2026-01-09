import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import StaleElementReferenceException


def extrair_produto_ml(driver, url):
    print("🌐 Abrindo produto no Mercado Livre...")
    driver.get(url)

    wait = WebDriverWait(driver, 40)

    # =========================
    # TÍTULO (H1)
    # =========================
    titulo_el = wait.until(
        EC.presence_of_element_located((By.TAG_NAME, "h1"))
    )
    titulo = titulo_el.text.strip()

    # =========================
    # DESCRIÇÃO CURTA (meta tag)
    # =========================
    try:
        meta_desc = driver.find_element(
            By.XPATH, "//meta[@name='description']"
        ).get_attribute("content")
        descricao_curta = meta_desc.strip() if meta_desc else titulo
    except:
        descricao_curta = titulo

    # =========================
    # DESCRIÇÃO COMPLETA
    # =========================
    try:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight/2);")
        time.sleep(2)

        desc_el = driver.find_element(
            By.CSS_SELECTOR,
            "div.ui-pdp-description__content"
        )
        descricao = desc_el.text.strip()
    except:
        descricao = descricao_curta

    # =========================
    # PREÇO ATUAL
    # =========================
    preco = 0.0
    try:
        preco_el = wait.until(
            EC.presence_of_element_located((
                By.CSS_SELECTOR,
                "span.price-tag-fraction"
            ))
        )
        preco_txt = preco_el.text.strip()
        preco = float(preco_txt.replace(".", "").replace(",", "."))
    except:
        preco = 0.0

    # =========================
    # PREÇO RISCADO
    # =========================
    try:
        preco_riscado_el = driver.find_element(
            By.CSS_SELECTOR,
            ".ui-pdp-price__secondary .andes-money-amount__fraction"
        )
        preco_riscado_txt = preco_riscado_el.text.strip()
        preco_original = float(preco_riscado_txt.replace(".", "").replace(",", "."))
    except:
        preco_original = preco

    # =========================
    # IMAGENS EM HD
    # =========================
    imagens = []
    imgs = driver.find_elements(By.XPATH, "//img")

    for img in imgs:
        try:
            src = img.get_attribute("src")
        except StaleElementReferenceException:
            continue

        if not src:
            continue

        if "mlstatic.com" in src and "D_Q_NP" in src:
            img_hd = (
                src
                .replace("D_Q_NP", "D_NQ_NP")
                .replace("-R.webp", "-O.webp")
                .replace("-R.jpg", "-O.jpg")
            )
            imagens.append(img_hd)

    imagens = list(dict.fromkeys(imagens))

    if not imagens:
        raise Exception("❌ Nenhuma imagem HD encontrada no Mercado Livre")

    imagem_principal = imagens[0]

    print("✅ Produto extraído com sucesso!")
    print(f"🏷️ Título: {titulo}")
    print(f"📄 Descrição curta: {descricao_curta[:40]}...")
    print(f"📄 Descrição longa: {descricao[:40]}...")
    print(f"💰 Preço atual: {preco}")
    print(f"💸 Preço original: {preco_original}")
    print(f"🖼️ Imagem principal: {imagem_principal}")

    return {
        "titulo": titulo,
        "descricao_curta": descricao_curta,
        "descricao": descricao,
        "preco": preco,
        "preco_original": preco_original,
        "imagem": imagem_principal,
        "imagens": imagens,
        "link": url
    }
