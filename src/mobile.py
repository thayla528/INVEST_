"""Compatibilidade com as funções legadas usadas pelo módulo mobile."""

from services.auth_service import cadastro as _cadastro
from services.auth_service import get_login
from validation import CadastroDraft


async def cadastro(nome, email, cpf, senha, telefone):
    """Mantém os argumentos legados; aguarde a operação assíncrona."""
    return await _cadastro(
        CadastroDraft(
            nome=nome,
            email=email,
            cpf=cpf,
            senha=senha,
            confirmar_senha=senha,
            telefone=telefone,
        )
    )


async def login(draft):
    return await get_login(draft)
