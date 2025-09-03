# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# --- Configurações de Conexão ---
REDIS_URL = os.getenv('REDIS_URL')
GSPREAD_CREDENTIALS = os.getenv('GSPREAD_CREDENTIALS')

# --- Configurações da Ferramenta BIA ---
BIA_TEMPLATE_PATH = "assets/dicionario_template.docx"
BIA_PORTAL_URL = "https://dadosabertos.go.gov.br"

# --- Configurações da Ferramenta PINE ---
PINE_SHEET_NAME = "RELATORIO"
PINE_WORKSHEET_NAME = "Página1"

# --- Configurações do CPF Scanner ---
CPF_SCANNER_SHEET_NAME = "RELATORIO_CPFS"
CPF_SCANNER_WORKSHEET_NAME = "Resultados"
CPF_SCANNER_DEFAULT_PORTAL_URL = "https://dados.gov.br"
CPF_SCANNER_MAX_WORKERS = 6
CPF_SCANNER_BATCH_SIZE_CRON = 100
CPF_SCANNER_JSON_SIZE_LIMIT = 2 * 1024 * 1024
CPF_SCANNER_CSV_MAX_LINES = 500

# --- Fila (RQ) ---
REDIS_QUEUE_NAME = "default"
