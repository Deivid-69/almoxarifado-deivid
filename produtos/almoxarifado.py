# produtos/almoxarifado.py
from produtos.produto import Produto


class Almoxarifado:
    def _init_(self, local):
        self.local = local
        self.produtos = []

    def adicionar(self, produto: Produto):
        self.produtos.append(produto)

    def buscar(self, codigo):
        for p in self.produtos:
            if p.codigo == codigo:
                return p
        return None

    def listar(self):
        return [p.listar_produtos() for p in self.produtos]