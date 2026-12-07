# produtos/repositorio.py — instância única do almoxarifado e busca de produtos
from produtos.almoxarifado import Almoxarifado
from produtos.produto import Produto

_ALMOXARIFADO = Almoxarifado("Lages")

# Produtos iniciais do Anexo da Aula 4 (nome, preço, quantidade, categoria, peso, código)
_ALMOXARIFADO.adicionar(Produto("Luva de vaqueta", 18.50, 12, "EPI", 0.20, "P001"))
_ALMOXARIFADO.adicionar(Produto("Óculos de proteção", 12.25, 3, "EPI", 0.05, "P002"))
_ALMOXARIFADO.adicionar(Produto("Broca 8 mm", 9.75, 0, "Ferramentas", 0.10, "P003"))
_ALMOXARIFADO.adicionar(Produto("Paquímetro 150 mm", 85.00, 8, "Medição", 0.30, "P004"))

# Devolve o objeto Almoxarifado com todos os produtos
def almoxarifado() -> Almoxarifado:
    return _ALMOXARIFADO

# Devolve o Produto com esse código, ou None
def buscar(codigo: str) -> Produto | None:
    return _ALMOXARIFADO.buscar(codigo)