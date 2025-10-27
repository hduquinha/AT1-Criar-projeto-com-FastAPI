import pytest
from fastapi.testclient import TestClient
from app.main import app, alunos, Aluno

client = TestClient(app)


@pytest.fixture(autouse=True)
def limpar_alunos():
    alunos.clear()
    alunos.append(Aluno(id=1, nome="Henrique", email="henrique@gmail.net"))


def test_get_alunos_ok():
    resposta = client.get("/alunos")
    assert resposta.status_code == 200
    assert resposta.json() == [
        {"id": 1, "nome": "Henrique", "email": "henrique@gmail.net"}
    ]


def test_get_alunos_vazio():
    alunos.clear()
    resposta = client.get("/alunos")
    assert resposta.status_code == 404


def test_get_aluno_ok():
    resposta = client.get("/alunos/1")
    assert resposta.status_code == 200
    assert resposta.json()["id"] == 1


def test_get_aluno_inexistente():
    resposta = client.get("/alunos/99")
    assert resposta.status_code == 404


def test_post_aluno_ok():
    resposta = client.post(
        "/alunos",
    json={"id": 2, "nome": "Maria", "email": "maria@example.com"},
    )
    assert resposta.status_code == 201
    assert resposta.json()["id"] == 2


def test_post_aluno_duplicado():
    resposta = client.post(
        "/alunos",
    json={"id": 1, "nome": "Henrique", "email": "henrique@gmail.net"},
    )
    assert resposta.status_code == 409
