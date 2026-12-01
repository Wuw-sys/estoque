# usuarios/repositorio.py — dados iniciais de usuários e sessões em memória
import secrets
from usuarios.usuarios import Usuario

_USUARIOS = [
    Usuario("1001", "Ana Souza", "senai123", ["solicitante"], supervisor="1002"),
    Usuario("1002", "Bruno Lima", "senai123", ["supervisor", "solicitante"]),
    Usuario("1003", "Carla Mendes", "senai123", ["almoxarifado"]),
]

_TOKENS: dict[str, Usuario] = {}

def autenticar(matricula: str, senha: str) -> str | None:
    for u in _USUARIOS:
        # Usa o hash com sal da classe Usuario para validar a senha
        if u.matricula == matricula and u.conferir_senha(senha):
            token = secrets.token_hex(16)
            _TOKENS[token] = u
            return token
    return None
def buscar_por_token(token: str) -> Usuario | None:
    return _TOKENS.get(token)