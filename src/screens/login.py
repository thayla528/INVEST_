
"""Tela de acesso com o serviço de autenticação já existente."""

import asyncio
from dataclasses import replace

import flet as ft
import theme

from components.auth_context import AuthContext
from components.auth_forms import AuthFrame, LoginCard
from components.screen import Screen
from services.auth_service import get_login
from validation import LoginDraft, validar_login


@ft.component
def LoginScreen():
    page = ft.context.page

    auth, set_auth = ft.use_context(AuthContext)

    draft, set_draft = ft.use_state(LoginDraft)
    submitted, set_submitted = ft.use_state(False)
    notice, set_notice = ft.use_state("")

    errors = validar_login(draft) if submitted else {}

    def edit(field, value):
        set_draft(
            lambda previous: replace(previous, **{field: value})
        )
        set_notice("")

    def ir_inicio():
        page.navigate("/")

    def ir_cadastro():
        page.navigate("/cadastro")

    def recuperar_senha():
        page.navigate("/esqueci-senha")

    async def enviar():
        set_submitted(True)

        if validar_login(draft):
            return

        set_notice("Autenticando...")

        try:
            # LOGIN: EXECUTAR SERVIÇO DE AUTENTICAÇÃO
            resultado = await asyncio.to_thread(get_login, draft)

            print("Resposta da API:", resultado)

            token = resultado.get("access_token")

            if token:
                # AUTENTICAÇÃO: SALVAR TOKEN NO CONTEXTO
                set_auth({"access_token": token})

                # LOGIN: REDIRECIONAR PARA PAINEL
                page.navigate("/painel")

            elif resultado.get("erros"):
                set_notice("Verifique os campos informados.")

            else:
                set_notice(
                    resultado.get(
                        "msg",
                        "Não foi possível realizar o login."
                    )
                )

        except Exception as erro:
            print("ERRO NO LOGIN:", repr(erro))

            set_notice(
                "Não foi possível concluir o login. Tente novamente."
            )

    width = max(280, min((page.width or 540) - 40, 500))

    return Screen(
        "Entrar",
        AuthFrame(
            LoginCard(
                draft,
                errors,
                notice,
                width,
                edit,
                enviar,
                recuperar_senha,
                ir_cadastro
            ),
            ir_inicio,
            116
        ),
        show_appbar=False,
    )
