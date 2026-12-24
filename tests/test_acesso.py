import re

import pytest
from fastapi.testclient import TestClient

from main import app
from Models.user import UserRole
from Utils.security import create_access_token

client = TestClient(app)

PUBLICAS = {("GET", "/"), ("POST", "/auth/login")}
ROTAS = sorted(
    (metodo.upper(), caminho)
    for caminho, metodos in app.openapi()["paths"].items()
    for metodo in metodos
    if (metodo.upper(), caminho) not in PUBLICAS
)


def cabecalho(papel):
    token = create_access_token({"sub": "1", "email": "teste@example.com", "role": papel.value})
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.parametrize("metodo,caminho", ROTAS)
def test_rota_exige_login(metodo, caminho):
    url = re.sub(r"{\w+}", "1", caminho)
    assert client.request(metodo, url, json={}).status_code == 401


COMERCIAL = {UserRole.ADMIN, UserRole.MANAGER, UserRole.STOCK}
FINANCEIRO = {UserRole.ADMIN, UserRole.MANAGER}
ESTOQUE = {UserRole.ADMIN, UserRole.STOCK}


# O corpo vazio dá 422, que só aparece para quem passou pela permissão.
@pytest.mark.parametrize("papel", list(UserRole))
@pytest.mark.parametrize("metodo,url,liberados,resposta", [
    ("GET", "/orders/", COMERCIAL, 200),
    ("GET", "/partners/", COMERCIAL, 200),
    ("GET", "/products/", COMERCIAL, 200),  # a tela de Pedidos lista os produtos
    ("POST", "/products/", ESTOQUE, 422),
    ("GET", "/transactions/", FINANCEIRO, 200),
    ("POST", "/transactions/", FINANCEIRO, 422),
    ("PUT", "/transactions/999", FINANCEIRO, 422),
    ("DELETE", "/transactions/999", FINANCEIRO, 204),
])
def test_perfil_acessa_so_o_que_pode(metodo, url, liberados, resposta, papel):
    obtida = client.request(metodo, url, json={}, headers=cabecalho(papel))
    assert obtida.status_code == (resposta if papel in liberados else 403)
