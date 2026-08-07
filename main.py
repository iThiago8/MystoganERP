import os
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from Data.connection import engine, Base

# Importar TODOS os models para que o SQLAlchemy registre os mappers/relationships
from Models.user import User
from Models.employee import Employee
from Models.department import Department
from Models.role import Role
from Models.partner import Partner
from Models.product import Product
from Models.stock_movement import StockMovement
from Models.transaction import Transaction
from Models.delivery import Delivery
from Models.order import Order, OrderItem


# Importa os controllers
from Controllers import (
    auth_controller,
    department_controller,
    role_controller,
    employee_controller,
    product_controller,
    stock_movement_controller,
    transaction_controller,
    delivery_controller,
    partner_controller,
    order_controller,
)


app = FastAPI(
    title="Mystogan ERP",
    description="Sistema ERP empresarial",
    version="1.0.0",
)

# Registra as rotas
app.include_router(auth_controller.router)
app.include_router(department_controller.router)
app.include_router(role_controller.router)
app.include_router(employee_controller.router)
app.include_router(product_controller.router)
app.include_router(stock_movement_controller.router)
app.include_router(transaction_controller.router)
app.include_router(delivery_controller.router)
app.include_router(partner_controller.router)
app.include_router(order_controller.router)

@app.get("/api/health", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "ERP online"}


# Em producao o frontend e servido pela mesma origem, entao o CORS so importa
# para o `npm run dev` local. ALLOWED_ORIGINS permite liberar outras origens.
allowed_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5173,http://127.0.0.1:5173"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in allowed_origins.split(",") if origin.strip()],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


# --- Frontend (build do React) ---
# O Dockerfile copia o `frontend/dist` para /app/static. Rodando local sem build
# a pasta nao existe e a aplicacao serve apenas a API.
STATIC_DIR = Path(__file__).parent / "static"

# Prefixos das rotas da API: nao devem cair no fallback do SPA
API_PREFIXES = (
    "api", "auth", "departments", "roles", "employees", "products",
    "stock-movements", "transactions", "deliveries", "partners", "orders",
    "docs", "redoc", "openapi.json",
)

if STATIC_DIR.is_dir():

    # Registrado por ultimo: so recebe o que nenhuma rota acima atendeu
    @app.get("/{full_path:path}", include_in_schema=False)
    def serve_spa(full_path: str):
        if full_path.split("/")[0] in API_PREFIXES:
            raise HTTPException(status_code=404, detail="Not Found")

        requested = (STATIC_DIR / full_path).resolve()

        # Serve o arquivo estatico se existir e estiver dentro de STATIC_DIR
        if full_path and requested.is_file() and requested.is_relative_to(STATIC_DIR.resolve()):
            return FileResponse(requested)

        # Qualquer outra rota e do react-router: devolve o index.html
        return FileResponse(STATIC_DIR / "index.html")
