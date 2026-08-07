# entrypoint.py
import os
import subprocess
import sys
import time

from sqlalchemy import text

from Data.connection import engine


def wait_for_database(attempts=30, delay=2):
    """O container sobe antes do Postgres estar pronto; espera a conexao abrir."""
    for attempt in range(1, attempts + 1):
        try:
            with engine.connect() as connection:
                connection.execute(text("SELECT 1"))
            print("Banco disponivel.")
            return
        except Exception as error:
            print(f"Banco indisponivel ({attempt}/{attempts}): {error}")
            time.sleep(delay)

    sys.exit("Nao foi possivel conectar ao banco de dados.")


wait_for_database()

print("Rodando seed...")
seed = subprocess.run([sys.executable, "-m", "Utils.seed"])
if seed.returncode != 0:
    sys.exit("Seed falhou, abortando o start.")

print("Iniciando servidor...")
command = [
    "uvicorn", "main:app",
    "--host", "0.0.0.0",
    "--port", os.getenv("PORT", "8000"),
]

# Reload so em desenvolvimento (docker-compose), nunca em producao
if os.getenv("RELOAD", "false").lower() == "true":
    command.append("--reload")

# execvp troca o processo para o uvicorn receber SIGTERM direto da plataforma
os.execvp(command[0], command)
