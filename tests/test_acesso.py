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


@pytest.mark.parametrize("url", ["/orders/", "/partners/"])
@pytest.mark.parametrize("papel", list(UserRole))
def test_comercial_so_para_quem_ve_a_tela(url, papel):
    liberado = papel in (UserRole.ADMIN, UserRole.MANAGER, UserRole.STOCK)
    resposta = client.get(url, headers=cabecalho(papel))
    assert resposta.status_code == (200 if liberado else 403)
