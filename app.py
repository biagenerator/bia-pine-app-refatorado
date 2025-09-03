# app.py
import streamlit as st
import os
import redis
from ckan_tools.cpf_scanner.core import iniciar_varredura_completa
import config

st.set_page_config(page_title="Ferramentas CKAN", layout="wide")

st.title("FERRAMENTAS DE APOIO AO CKAN")

# Função para conectar ao Redis (opcional)
@st.cache_resource
def conectar_redis():
    if not config.REDIS_URL:
        return None
    try:
        conn = redis.from_url(config.REDIS_URL, decode_responses=True)
        conn.ping()
        return conn
    except redis.exceptions.RedisError as e:
        st.error(f"Não foi possível conectar ao Redis: {e}")
        return None

conn_redis = conectar_redis()

st.header("Scanner de CPFs")

portal_url = st.text_input("Link do portal CKAN para varrer:", value=config.CPF_SCANNER_DEFAULT_PORTAL_URL)

if st.button("Executar Varredura Completa"):
    if not portal_url:
        st.error("Informe o link do portal.")
    else:
        st.info("Iniciando varredura completa. Aguarde...")
        try:
            resultado = iniciar_varredura_completa(
                portal_url=portal_url,
                max_workers=config.CPF_SCANNER_MAX_WORKERS,
                batch_size=config.CPF_SCANNER_BATCH_SIZE_CRON,
                redis_conn=conn_redis
            )
            progresso = resultado.get("batch_to", 0)
            total = resultado.get("total_manifest", 0)
            st.success(f"Varredura concluída! Progresso: {progresso}/{total}")
            st.json(resultado)
        except Exception as e:
            st.error(f"Ocorreu um erro durante a varredura: {e}")
