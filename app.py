# app.py
import streamlit as st
import os
import redis
from rq import Queue
import config
from ckan_tools.bia import gerar_dicionario_word
from ckan_tools.pine import atualizar_planilha

st.set_page_config(page_title="Ferramentas CKAN", layout="wide")

@st.cache_resource
def conectar_redis():
    if not config.REDIS_URL: return None
    try:
        conn = redis.from_url(config.REDIS_URL, decode_responses=True)
        conn.ping()
        return conn
    except redis.exceptions.RedisError as e:
        st.error(f"Não foi possível conectar ao Redis: {e}")
        return None

if "caminho_docx_gerado" not in st.session_state: st.session_state.caminho_docx_gerado = None
if "ultimo_job_id" not in st.session_state: st.session_state.ultimo_job_id = None

st.title("FERRAMENTAS DE APOIO AO CKAN")

conn_redis = conectar_redis()
google_creds = config.GSPREAD_CREDENTIALS

opcao = st.sidebar.radio("Selecione a ferramenta:", ["Gerar Dicionário de Dados (BIA)", "Monitorar Portal (PINE)", "Verificar CPFs (Scanner)"])

if opcao == "Gerar Dicionário de Dados (BIA)":
    st.header("Gerador de Dicionário de Dados (BIA)")
    recurso_url = st.text_input("Link do recurso CKAN:", placeholder="https://dadosabertos.go.gov.br/dataset/...")
    if st.button("Gerar Documento"):
        if not recurso_url: st.error("Por favor, informe o link do recurso.")
        elif not os.path.exists(config.BIA_TEMPLATE_PATH): st.error(f"Template não encontrado em: {config.BIA_TEMPLATE_PATH}")
        else:
            with st.spinner("Processando..."):
                try:
                    caminho = gerar_dicionario_word(recurso_url, config.BIA_PORTAL_URL, config.BIA_TEMPLATE_PATH)
                    st.session_state.caminho_docx_gerado = caminho
                    st.success("Documento gerado com sucesso!")
                except Exception as e: st.error(f"Ocorreu um erro: {e}")
    if st.session_state.caminho_docx_gerado and os.path.exists(st.session_state.caminho_docx_gerado):
        with open(st.session_state.caminho_docx_gerado, "rb") as f:
            st.download_button("Baixar Dicionário (.docx)", data=f, file_name=os.path.basename(st.session_state.caminho_docx_gerado))

elif opcao == "Monitorar Portal (PINE)":
    st.header("Monitor de Portal de Dados Abertos (PINE)")
    portal_url = st.text_input("Link do portal CKAN:", value=config.BIA_PORTAL_URL)
    verificar_urls = st.checkbox("Verificar links de recursos (lento)", value=False)
    if st.button("Atualizar Planilha"):
        if not portal_url: st.error("Por favor, informe o link do portal.")
        elif not google_creds: st.error("Credenciais do Google (GSPREAD_CREDENTIALS) não configuradas.")
        else:
            st.info("Iniciando a extração...")
            sucesso, msg = atualizar_planilha(portal_url, verificar_urls)
            if sucesso: st.success(msg)
            else: st.error(msg)

elif opcao == "Verificar CPFs (Scanner)":
    st.header("Verificador de CPFs Não Mascarados")
    portal_url_cpf = st.text_input("Link do portal CKAN para varrer:", key="portal_cpf", value=config.CPF_SCANNER_DEFAULT_PORTAL_URL)
    if st.button("Iniciar Varredura em Fila"):
        if not portal_url_cpf: st.error("Informe o link do portal.")
        elif not conn_redis: st.error("Conexão com o Redis é necessária para enfileirar tarefas.")
        else:
            try:
                q = Queue(connection=conn_redis, name=config.REDIS_QUEUE_NAME)
                job = q.enqueue('ckan_tools.cpf_scanner.core.iniciar_varredura_completa', portal_url_cpf, job_timeout='12h')
                st.session_state.ultimo_job_id = job.id
                st.success(f"Tarefa enviada para a fila! Job ID: {job.id}")
            except Exception as e: st.error(f"Falha ao enfileirar a tarefa: {e}")
    st.markdown("---")
    st.subheader("Status do Job")
    job_id_input = st.text_input("Informe o Job ID:", value=st.session_state.get("ultimo_job_id", ""))
    if st.button("Checar Status"):
        if not job_id_input: st.warning("Informe um Job ID.")
        elif not conn_redis: st.error("Sem conexão com o Redis para checar o status.")
        else:
            try:
                q = Queue(connection=conn_redis, name=config.REDIS_QUEUE_NAME)
                job = q.fetch_job(job_id_input.strip())
                if job is None: st.error("Job não encontrado.")
                else:
                    st.json({'id': job.id, 'status': job.get_status(), 'meta': job.meta, 'resultado': job.result})
            except Exception as e: st.error(f"Erro ao consultar o job: {e}")
