# api/deps.py — autenticaçao via token e dependencia do usuario logado
from typing import Annotated
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from usuarios import repositorio as usuarios_repo

# declara o esquema "bearer": é isso que faz o botao Authorize aparecer em /docs.
# auto_error=False para quem responder "sem token" ser a nossa mensagem, com 401.
esquema = HTTPBearer(auto_error=False)

def obter_token(
    credenciais: Annotated[HTTPAuthorizationCredentials | None, Depends(esquema)] = None,
):
    if credenciais is None:
        raise HTTPException(status_code=401, detail="Token não informado.")
    return credenciais

def obter_usuario_atual(
    credenciais: Annotated[HTTPAuthorizationCredentials | None, Depends(esquema)] = None,
):
    if credenciais is None:
        raise HTTPException(status_code=401, detail="Token não informado.")
    usuario = usuarios_repo.controle().usuario_logado(credenciais.credentials)
    if usuario is None:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado.")
    return usuario

UsuarioAtual = Annotated[object, Depends(obter_usuario_atual)]

# As credenciais (token) da requisição; usado no logout: credencial.credentials
Token = Annotated[HTTPAuthorizationCredentials, Depends(obter_token)]