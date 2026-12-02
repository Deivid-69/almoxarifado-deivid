# produtos/produto.py — a classe que representa um produto individual

class Produto:
    def __init__(self, codigo, nome, quantidade, preco):
        self.codigo = codigo
        self.nome = nome
        self.quantidade = quantidade
        self.preco = preco
    def entrada(self, qtd):
        if qtd <= 0:
            return False
        self.quantidade += qtd
        return True

    def saida(self, qtd):
        if qtd <= 0 or self.quantidade < qtd:
            return False
        self.quantidade -= qtd
        return True

    def listar_produtos(self):
        # determina a situaçao do estoque baseada na quantidade
        situacao = "OK" if self.quantidade > 0 else "Sem estoque"
        return {
            "codigo": self.codigo,
            "nome": self.nome,
            "quantidade": self.quantidade,
            "preco": self.preco,
            "situacao": situacao
        }