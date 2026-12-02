# produtos/repositorio.py
from produtos.almoxarifado import Almoxarifado
from produtos.produto import Produto

_almax = Almoxarifado("Lages")
_almax.adicionar(Produto("P001", "Luva de vaqueta", 12, 18.50))
_almax.adicionar(Produto("P002", "Óculos de proteção", 3, 12.25))
_almax.adicionar(Produto("P003", "Broca 8 mm", 0, 9.75))
_almax.adicionar(Produto("P004", "Paquímetro 150 mm", 8, 85.00))


def almoxarifado():
    return _almax


def buscar(codigo):
    return _almax.buscar(codigo)