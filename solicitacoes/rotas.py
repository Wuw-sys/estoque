# solicitacoes/rotas.py — rotas de solicitações de compra
# As rotas não decidem nada: recebem, chamam o serviço e devolvem.
from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from solicitacoes import servico

router = APIRouter(prefix="/pedidos", tags=["Solicitações de compra"])


# O formato do que chega
class ItemPedido(BaseModel):
    codigo: str
    quantidade: int


class NovoPedido(BaseModel):
    itens: list[ItemPedido]


class Motivo(BaseModel):
    motivo: str


@router.get("", summary="Listar solicitações")
def listar_pedidos(quem: UsuarioAtual):
    return servico.listar(quem)


@router.post("", status_code=201, summary="Abrir solicitação de compra")
def abrir_pedido(dados: NovoPedido, quem: UsuarioAtual):
    itens = [item.model_dump() for item in dados.itens]
    return servico.criar(quem, itens)


@router.get("/{numero}", summary="Consultar solicitação pelo número")
def consultar_pedido(numero: str, quem: UsuarioAtual):
    return servico.buscar(numero)


@router.patch("/{numero}/aprovar", summary="Aprovar solicitação")
def aprovar_pedido(numero: str, quem: UsuarioAtual):
    return servico.aprovar(quem, numero)


@router.patch("/{numero}/reprovar", summary="Reprovar solicitação")
def reprovar_pedido(numero: str, dados: Motivo, quem: UsuarioAtual):
    return servico.reprovar(quem, numero, dados.motivo)


@router.patch("/{numero}/avancar", summary="Avançar status da solicitação")
def avancar_pedido(numero: str, quem: UsuarioAtual):
    return servico.avancar(quem, numero)


@router.patch("/{numero}/cancelar", summary="Cancelar solicitação")
def cancelar_pedido(numero: str, dados: Motivo, quem: UsuarioAtual):
    return servico.cancelar(quem, numero, dados.motivo)