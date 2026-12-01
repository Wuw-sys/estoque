# produtos/rotas.py — endereços da API para produtos e estoque
from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from produtos import servico

router = APIRouter(prefix="/produtos", tags=["Produtos e estoque"])

# Formato do corpo JSON recebido nas rotas de entrada e saída
class QuantidadeEntrada(BaseModel):
    quantidade: int

# Lista todos os produtos e suas situações no estoque
@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)

# Registra entrada de quantidade em um produto pelo código
@router.post("/{codigo}/entrada", summary="Registrar entrada no estoque")
def registrar_entrada(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.entrada(quem, codigo, dados.quantidade)

# Registra saída de quantidade em um produto pelo código
@router.post("/{codigo}/saida", summary="Registrar saída do estoque")
def registrar_saida(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.saida(quem, codigo, dados.quantidade)