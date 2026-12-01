# usuarios/servico.py — regras de autenticação
from fastapi import HTTPException
from usuarios import repositorio as repo

def login(matricula: str, senha: str) -> dict:
    token = repo.autenticar(matricula, senha)
    if not token:
        raise HTTPException(status_code=401, detail="Matrícula ou senha inválida.")
    return {"token": token}