# produtos/repositorio.py — instância única do almoxarifado e busca de produtos
from produtos.almoxarifado import Almoxarifado
from produtos.produto import Produto

_ALMOXARIFADO = Almoxarifado("Principal")

# Produtos iniciais para testes e consultas da API
_ALMOXARIFADO.adicionar(Produto("Caneta Azul", 2.5, 10, "Papelaria", 0.02, "P002"))
_ALMOXARIFADO.adicionar(Produto("Resma A4", 25.0, 0, "Papelaria", 2.3, "P003"))

def almoxarifado() -> Almoxarifado:
    return _ALMOXARIFADO

def buscar(codigo: str) -> Produto | None:
    return _ALMOXARIFADO.buscar(codigo)