from fastapi.testclient import TestClient

from app.main import app

cliente = TestClient(app)

DADOS = {
    "descricao": "Aluguel",
    "categoria": "Moradia",
    "tipo": "despesa",
    "valor": "1500.00",
    "data_vencimento": "2026-12-30",
}


def test_criar_e_buscar_transacao():
    resposta = cliente.post("/transacoes", json=DADOS)
    assert resposta.status_code == 201
    id_transacao = resposta.json()["id"]
    assert cliente.get(f"/transacoes/{id_transacao}").status_code == 200


def test_valor_negativo_e_recusado():
    resposta = cliente.post("/transacoes", json={**DADOS, "valor": "-10"})
    assert resposta.status_code == 422


def test_buscar_inexistente_retorna_404():
    assert cliente.get("/transacoes/9999").status_code == 404


def test_liquidar_duas_vezes_retorna_400():
    id_transacao = cliente.post("/transacoes", json=DADOS).json()["id"]
    assert cliente.post(f"/transacoes/{id_transacao}/liquidar").status_code == 200
    assert cliente.post(f"/transacoes/{id_transacao}/liquidar").status_code == 400