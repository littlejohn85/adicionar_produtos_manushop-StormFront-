from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login_manushop(driver, email, password):
    wait = WebDriverWait(driver, 40)

    print("🔐 Preenchendo login Manushop...")

    # campo email
    campo_email = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='email']"))
    )
    campo_email.clear()
    campo_email.send_keys(email)

    # campo senha
    campo_senha = wait.until(
        EC.presence_of_element_located((By.XPATH, "//input[@type='password']"))
    )
    campo_senha.clear()
    campo_senha.send_keys(password)

    # botão entrar
    botao_entrar = wait.until(
        EC.element_to_be_clickable((
            By.XPATH,
            "//button[.//span[contains(text(),'Entrar')] or contains(.,'Entrar')]"
        ))
    )
    botao_entrar.click()

    print("⏳ Aguardando redirecionamento para o dashboard...")

    # aguarda URL OU botão do dashboard
    wait.until(
        EC.any_of(
            EC.url_contains("/dashboard"),
            EC.presence_of_element_located((
                By.XPATH,
                "//button[contains(.,'Novo Produto')]"
            ))
        )
    )

    print("✅ Login realizado com sucesso")
