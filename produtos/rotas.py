# produtos/rotas.py — estoque

from fastapi import APIRouter
from pydantic import BaseModel

from api.deps import UsuarioAtual
from produtos import servico

router = APIRouter(prefix="/produtos", tags=["Produtos e estoque"])

class QuantidadeEntrada(BaseModel):
    quantidade: int

@router.get("", summary="Listar o estoque")
def listar(quem: UsuarioAtual):
    return servico.listar(quem)

@router.post("/{codigo}/entrada", summary="Dar entrada no estoque")
def entrada(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.entrada(quem, codigo, dados.quantidade)

@router.post("/{codigo}/saida", summary="Dar saída no estoque")
def saida(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.saida(quem, codigo, dados.quantidade)

rotas.py
1 KB
# papeis.py — define os cargos e o que cada um pode fazer

PERMISSOES = {
    "solicitante": ["abrir_pedido", "ver_produtos"],
    "supervisor": ["aprovar_pedido", "ver_produtos"],
    "almoxarifado": ["andamento_pedido", "cancelar_pedido", "ver_produtos", "movimentar_estoque"],
    "admin": ["mudar_papeis", "ver_produtos"],
}

# Devolve a lista de cargos que existem
def papeis_validos():
    return list(PERMISSOES.keys())

# Devolve o que um cargo pode fazer (lista vazia se o cargo não existe)
def permissoes_do_papel(papel):
    return PERMISSOES.get(papel, [])
@router.post("/{codigo}/saida", summary="Dar saída no estoque")
def saida(codigo: str, dados: QuantidadeEntrada, quem: UsuarioAtual):
    return servico.saida(quem, codigo, dados.quantidade)