from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


class Aluno(BaseModel):
    id: int
    nome: str
    email: str


app = FastAPI()

alunos = [Aluno(id=1, nome="Henrique", email="henrique@gmail.net")]


@app.get("/alunos")
def listar_alunos():
    if not alunos:
        raise HTTPException(status_code=404, detail="Nenhum aluno cadastrado")
    return alunos


@app.get("/alunos/{id}")
def buscar_aluno(id: int):
    for aluno in alunos:
        if aluno.id == id:
            return aluno
    raise HTTPException(status_code=404, detail="Aluno não encontrado")


@app.post("/alunos", status_code=201)
def criar_aluno(aluno: Aluno):
    for item in alunos:
        if item.id == aluno.id:
            raise HTTPException(status_code=409, detail="Aluno já existe")
    alunos.append(aluno)
    return aluno
