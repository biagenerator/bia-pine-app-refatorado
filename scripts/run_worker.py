# worker.py
import os, sys, redis
from rq import Worker, Queue, Connection
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import REDIS_URL, REDIS_QUEUE_NAME
if not REDIS_URL: raise RuntimeError("REDIS_URL não encontrada.")
conn = redis.from_url(REDIS_URL)
listen = [REDIS_QUEUE_NAME]
if __name__ == '__main__':
    print(f"Iniciando worker para a fila: {listen}...")
    with Connection(conn):
        worker = Worker(map(Queue, listen))
        worker.work()
