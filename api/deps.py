# api/deps.py — autenticação via token e dependência do usuário logado
from typing import Annotated
from fastapi import Depends, Header, HTTPException
from usuarios import repositorio as usuarios_repo

def obter_usuario_atual(authorization: Annotated[str | None, Header()] = None):
    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Token não informado.")
    token = authorization.removeprefix("Bearer ").strip()
    usuario = usuarios_repo.buscar_por_token(token)
    if usuario is None:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado.")
    return usuario

UsuarioAtual = Annotated[object, Depends(obter_usuario_atual)]