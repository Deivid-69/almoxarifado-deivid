# api/erros.py — erros padronizados da API
from fastapi import HTTPException

def proibido(mensagem: str = "Acesso negado."):
    return HTTPException(status_code=403, detail=mensagem)

def nao_encontrado(mensagem: str = "Recurso não encontrado."):
    return HTTPException(status_code=404, detail=mensagem)

def recusado(mensagem: str = "Operação não permitida."):
    return HTTPException(status_code=422, detail=mensagem)