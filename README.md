# BIA / PINE - Ferramentas de Apoio ao CKAN

Este é um aplicativo Streamlit que reúne um conjunto de ferramentas para auxiliar na gestão e monitoramento de portais de dados abertos baseados em CKAN.

## Funcionalidades

1.  **Gerador de Dicionário de Dados (BIA):** Gera um documento Word (`.docx`) contendo um dicionário de dados a partir de um recurso específico de um portal CKAN.
2.  **Monitor de Portal (PINE):** Varre todos os datasets de um portal CKAN, extrai metadados e atualiza uma planilha no Google Sheets.
3.  **Scanner de CPFs:** Realiza uma varredura em todos os recursos de um portal em busca de CPFs não mascarados, registrando as ocorrências em uma planilha no Google Sheets. A operação é executada em segundo plano usando Redis e RQ.

## Como Configurar

1.  **Clone o repositório.**
2.  **Instale as dependências:** `pip install -r requirements.txt`
3.  **Crie um arquivo `.env`** na raiz do projeto para as variáveis de ambiente:
    * `REDIS_URL`: URL de conexão do seu serviço Redis.
    * `GSPREAD_CREDENTIALS`: O conteúdo completo do JSON de credenciais da sua conta de serviço do Google.

## Como Executar

* **Aplicação Web:** `streamlit run app.py`
* **Worker em Segundo Plano:** `python scripts/run_worker.py`
