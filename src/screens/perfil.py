"""Perfil e encerramento da sessão JWT mantida em memória."""

import flet as ft
import theme
from components.auth_context import AuthContext
from components.screen import Screen


@ft.component
def PerfilScreen():
    page = ft.context.page
    auth, set_auth = ft.use_context(AuthContext)
    token = auth.get("access_token") if auth else None

    def sair():
        set_auth({"access_token": None})
        page.navigate("/")

    action = (
        ft.Button(content="Sair da conta", icon=ft.Icons.LOGOUT, on_click=sair, bgcolor=theme.CORES["surface-container"], color=theme.CORES["on-surface"])
        if token
        else ft.FilledButton(content="Entrar na conta", on_click=lambda: page.navigate("/login"), bgcolor=theme.CORES["primary"], color=theme.CORES["on-primary"])
    )
    profile_message = (
        "O JWT da sessão é mantido apenas em memória nesta etapa; dados do usuário e persistência serão conectados após confirmar o contrato real da API."
        if token
        else "Entre na sua conta para acessar as informações do perfil. A prévia não exibe dados pessoais fictícios."
    )
    body = ft.Column(expand=True, spacing=theme.Space.L, controls=[
        ft.Text("Meu perfil", style=theme.Text.TITLE, color=theme.CORES["on-surface-strong"]),
        ft.Container(padding=theme.Space.XL, bgcolor=theme.CORES["surface-container"], border=ft.Border.all(1, theme.CORES["outline"]), border_radius=theme.Radius.L, content=ft.Column(spacing=theme.Space.M, controls=[
            ft.Icon(ft.Icons.ACCOUNT_CIRCLE, size=44, color=theme.CORES["neon-pink"]),
            ft.Text("Perfil INVEST", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
            ft.Text(profile_message, style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
        ])),
        action,
    ])
    return Screen("Perfil", body, tab="/perfil")
