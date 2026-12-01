# usuarios/rotas.py — rotas de autenticação
from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from usuarios import servico

router = APIRouter(prefix="/auth", tags=["Autenticação"])

class DadosLogin(BaseModel):
    matricula: str
    senha: str

@router.post("/login")
def fazer_login(dados: DadosLogin):
    return servico.login(dados.matricula, dados.senha)

@router.get("/eu")
def quem_sou_eu(quem: UsuarioAtual):
    return {
        "matricula": quem.matricula,
        "nome": quem.nome,
        "papeis": getattr(quem, "papeis", []),
    }