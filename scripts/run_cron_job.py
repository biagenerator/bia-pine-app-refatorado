# runner_render.py
import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import CPF_SCANNER_DEFAULT_PORTAL_URL, CPF_SCANNER_BATCH_SIZE_CRON
from ckan_tools.cpf_scanner.core import buscar_cpfs_resumable

print("--- Iniciando execução do Cron Job ---")
resultado = buscar_cpfs_resumable(
    portal_url=CPF_SCANNER_DEFAULT_PORTAL_URL,
    batch_size=CPF_SCANNER_BATCH_SIZE_CRON,
    resume=True
)
progresso = resultado.get("batch_to", 0)
total = resultado.get("total_manifest", 0)
if total > 0:
    percentual = (progresso / total) * 100 if total > 0 else 0
    print(f"Lote processado. Progresso: {progresso} de {total} ({percentual:.2f}%)")
else:
    print("Manifesto não criado ou varredura concluída.")
print(f"Resultado do lote: {resultado}")
print("--- Finalizando execução do Cron Job ---")
