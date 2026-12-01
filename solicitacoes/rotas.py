# solicitacoes/rotas.py — rotas de solicitações de compra
from fastapi import APIRouter
from pydantic import BaseModel
from api.deps import UsuarioAtual
from solicitacoes import servico

router = APIRouter(prefix="/pedidos", tags=["Solicitações de compra"])

class ItemPedido(BaseModel):
    codigo: str
    quantidade: int

class NovoPedido(BaseModel):
    itens: list[ItemPedido]

@router.post("", status_code=201, summary="Abrir solicitação de compra")
def abrir_pedido(dados: NovoPedido, quem: UsuarioAtual):
    itens = [item.model_dump() for item in dados.itens]
    return servico.abrir(quem, itens)

@router.get("/{numero}", summary="Consultar solicitação pelo número")
def consultar_pedido(numero: str, quem: UsuarioAtual):
    return servico.buscar(quem, numero)

@router.patch("/{numero}/aprovar", summary="Aprovar solicitação")
def aprovar_pedido(numero: str, quem: UsuarioAtual):
    return servico.aprovar(quem, numero)

@router.patch("/{numero}/avancar", summary="Avançar status da solicitação")
def avancar_pedido(numero: str, quem: UsuarioAtual):
    return servico.avancar(quem, numero)