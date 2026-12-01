# main.py — ponto de entrada da API FastAPI
from fastapi import FastAPI
from usuarios.rotas import router as usuarios_router
from produtos.rotas import router as produtos_router
from solicitacoes.rotas import router as solicitacoes_router

app = FastAPI(title="Almoxarifado API")

@app.get("/saude")
def saude():
    return {"status": "ok"}

app.include_router(usuarios_router)
app.include_router(produtos_router)
app.include_router(solicitacoes_router)