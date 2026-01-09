from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from ml_scraper import extrair_produto_ml
from manushop_bot import cadastrar_produto
from manushop_login import login_manushop
import config


def main():
    print("🛒 Abrindo navegador...")
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    try:
        print("🔍 Buscando dados do Mercado Livre...")
        dados = extrair_produto_ml(driver, config.ML_PRODUCT_URL)

        print("➡️ Acessando login da Manushop...")
        driver.get(config.MANUSHOP_LOGIN_URL)

        login_manushop(
            driver,
            config.MANUSHOP_EMAIL,
            config.MANUSHOP_PASSWORD
        )

        print("🚀 Cadastrando produto...")
        cadastrar_produto(driver, dados)

        print("✅ Produto cadastrado com sucesso!")

    finally:
        # manter aberto para conferência
        pass
        # driver.quit()


if __name__ == "__main__":
    main()
