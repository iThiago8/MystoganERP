import os
import tempfile

# Precisa vir antes de importar o main: a conexão é criada no import.
os.environ["DATABASE_URL"] = f"sqlite:///{tempfile.mkdtemp()}/teste.db"
