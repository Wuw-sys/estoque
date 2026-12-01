# solicitacoes/repositorio.py — armazenamento de solicitações em memória
from solicitacoes.solicitacao import SolicitacaoCompra

_PEDIDOS: list[SolicitacaoCompra] = []
_CONTADOR = 1

def proximo_numero() -> str:
    global _CONTADOR
    numero = f"2026-{_CONTADOR:04d}"
    _CONTADOR += 1
    return numero

def salvar(pedido: SolicitacaoCompra) -> SolicitacaoCompra:
    _PEDIDOS.append(pedido)
    return pedido

def buscar(numero: str) -> SolicitacaoCompra | None:
    for p in _PEDIDOS:
        if getattr(p, "numero", None) == numero:
            return p
    return None