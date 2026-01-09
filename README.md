# 🛒 StormFront – Automação de Cadastro de Produtos (Scraping)

Projeto de **automação com Selenium** criado para popular automaticamente a loja virtual **StormFront**, construída com **Lovable (Manushop)**, utilizando **scraping de produtos do Mercado Livre**.

O sistema acessa um produto no Mercado Livre, extrai todas as informações relevantes (título, descrições, preços e imagens em alta resolução) e cadastra automaticamente o produto na loja StormFront via painel administrativo.

---

## 🎯 Objetivo do Sistema

Automatizar o processo operacional de cadastro de produtos afiliados, reduzindo trabalho manual e garantindo:

* Velocidade na adição de produtos
* Padronização de dados
* Redução de erros humanos
* Escalabilidade da loja virtual

O foco principal é **dropshipping / afiliados**, onde o produto aponta para o link externo do Mercado Livre.

---

## 🧠 Visão Geral da Arquitetura

```text
┌────────────┐
│  main.py   │  ← Orquestrador
└─────┬──────┘
      │
      ├──▶ ml_scraper.py      (Scraping Mercado Livre)
      │
      ├──▶ manushop_login.py  (Login Manushop / Lovable)
      │
      └──▶ manushop_bot.py    (Cadastro do produto)

config.py → URLs, credenciais e parâmetros globais
```

---

## 🔄 Fluxo Completo de Execução (DEBUG REAL)

### 1️⃣ Inicialização (`main.py`)

* Inicia o Chrome via Selenium
* Usa `webdriver_manager` para garantir compatibilidade
* Mantém o navegador aberto para conferência visual

```python
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
```

---

### 2️⃣ Scraping do Produto (`ml_scraper.py`)

A função `extrair_produto_ml()` executa:

* Abertura da página do produto
* Extração de:

  * Título (`<h1>`)
  * Descrição curta (meta description)
  * Descrição longa (HTML visível)
  * Preço atual
  * Preço original (riscado)
  * Imagens em alta resolução

#### 🖼️ Tratamento inteligente de imagens

As imagens do Mercado Livre são convertidas para **HD**:

```text
D_Q_NP → D_NQ_NP
-R.webp → -O.webp
```

Isso garante melhor apresentação visual na loja StormFront.

#### ⚠️ Validações críticas

* Remove duplicatas de imagens
* Ignora imagens quebradas
* Lança erro se nenhuma imagem válida for encontrada

---

### 3️⃣ Estrutura de Dados Retornada

```python
{
  "titulo": str,
  "descricao_curta": str,
  "descricao": str,
  "preco": float,
  "preco_original": float,
  "imagem": str,
  "imagens": list,
  "link": str
}
```

Este dicionário é o **contrato de dados** entre os módulos.

---

### 4️⃣ Login na Plataforma (`manushop_login.py`)

Automação do login na plataforma Lovable / Manushop:

* Preenche e-mail
* Preenche senha
* Clica no botão **Entrar**
* Aguarda redirecionamento para `/dashboard`

Uso de `WebDriverWait` evita erros de timing.

---

### 5️⃣ Cadastro do Produto (`manushop_bot.py`)

Fluxo interno:

1. Aguarda carregamento do dashboard
2. Clica em **Novo Produto**
3. Preenche:

   * URL da imagem
   * Título
   * Descrição
   * Preço
   * Link afiliado
4. Clica em **Adicionar Produto**

Todos os seletores foram testados manualmente antes da automação.

---

## ⚙️ Configurações (`config.py`)

Centraliza parâmetros sensíveis e reutilizáveis:

* URL do produto Mercado Livre
* URL de login Manushop
* Credenciais
* Tempos de espera

⚠️ **Recomendação:** usar `.env` para produção.

---

## 🧪 Arquivos Auxiliares

### `login_once.py`

Permite login manual único e salvamento de cookies para sessões futuras.

### `browser.py`

Abre o Chrome com perfil existente já logado (útil para debug e testes).

---

## ✅ Pontos Fortes do Sistema

* Modular
* Fácil manutenção
* Scraping inteligente
* Automação real de fluxo humano
* Escalável para múltiplos produtos
* Ideal para lojas afiliadas

---

## ⚠️ Limitações Conhecidas

* Dependente de layout (XPATH / CSS)
* Não usa API oficial do Mercado Livre
* Pode exigir ajustes se a Lovable mudar UI

---

## 🔒 Boas Práticas Recomendadas

* Usar `.env` para credenciais
* Versionar com `.gitignore`
* Implementar logs estruturados
* Criar fila de produtos

---

## 🚀 Próximas Evoluções

* Upload múltiplo de imagens
* Fila automática de produtos
* Headless mode
* Dashboard de status
* Integração com outras lojas

---

## 🧾 Conclusão

Este projeto representa uma **automação completa de e-commerce**, integrando scraping e cadastro automático de produtos na loja **StormFront**, construída com **Lovable**.

É uma base sólida para:

* Operação comercial real
* Escala de afiliados
* Produto SaaS futuro

---

📌 Desenvolvido para uso educacional e comercial.
