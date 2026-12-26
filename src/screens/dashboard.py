"""Painel mobile sem respostas inventadas enquanto o contrato REST não chega."""

import flet as ft
import theme

from components.auth_context import AuthContext
from components.dashboard import (
    EmptyChartCard,
    PortfolioSummary,
    QuickAction,
    SectionTitle,
)
from components.screen import Screen


@ft.component
def DashboardScreen():
    page = ft.context.page
    auth, _set_auth = ft.use_context(AuthContext)

    token = auth.get("access_token") if auth else None

    # CORES: ROSA NEON
    neon = "#FF00A8"
    roxo_neon = "#D900FF"

    # USUÁRIO: OBTER NOME
    usuario = auth.get("usuario", {}) if auth else {}

    nome = (
        usuario.get("nome")
        or usuario.get("nome_completo")
        or usuario.get("name")
        or "Investidor"
    )

    # SESSÃO: INFORMAÇÕES
    session_note = (
        "Sessão autenticada. Os valores serão exibidos quando as rotas reais da carteira forem conectadas."
        if token
        else "Prévia do painel: entre para carregar os dados reais da sua conta."
    )

    session_action = (
        ft.Container()
        if token
        else ft.TextButton(
            content="Entrar na conta",
            on_click=lambda: page.navigate("/login"),
        )
    )

    # SLOGAN: BRILHO NEON
    slogan = ft.Container(
        alignment=ft.Alignment.CENTER,
        padding=theme.Space.M,
        shadow=[
            ft.BoxShadow(
                blur_radius=20,
                spread_radius=2,
                color=neon,
                offset=ft.Offset(0, 0),
            ),
            ft.BoxShadow(
                blur_radius=35,
                spread_radius=1,
                color=roxo_neon,
                offset=ft.Offset(0, 0),
            ),
        ],
        content=ft.Image(
            src="images/Í Neon com Gráfico de Crescimento.png",
            width=220,
        ),
    )

    # SAUDAÇÃO: NOME DO USUÁRIO
    saudacao = ft.Column(
        spacing=theme.Space.XS,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                f"Olá, {nome}",
                style=theme.Text.TITLE,
                color=neon,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Seu espaço financeiro, em um só lugar.",
                style=theme.Text.BODY,
                color=theme.CORES["on-surface-muted"],
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    # SESSÃO: CARD INFORMATIVO
    session_card = ft.Container(
        padding=theme.Space.M,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, neon),
        border_radius=theme.Radius.M,
        shadow=[
            ft.BoxShadow(
                blur_radius=20,
                spread_radius=2,
                color=neon,
                offset=ft.Offset(0, 0),
            ),
            ft.BoxShadow(
                blur_radius=35,
                spread_radius=1,
                color=roxo_neon,
                offset=ft.Offset(0, 0),
            ),
        ],
        content=ft.Column(
            spacing=theme.Space.S,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text(
                    session_note,
                    style=theme.Text.LABEL,
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                session_action,
            ],
        ),
    )

    # PAINEL: CONTEÚDO PRINCIPAL
    body = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=theme.Space.L,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            slogan,

            saudacao,

            PortfolioSummary(
                lambda: page.navigate("/carteira")
            ),

            SectionTitle("Acesso rápido"),

            ft.Row(
                spacing=theme.Space.S,
                alignment=ft.MainAxisAlignment.CENTER,
                controls=[
                    QuickAction(
                        ft.Icons.ACCOUNT_BALANCE_WALLET,
                        "Minha carteira",
                        lambda: page.navigate("/carteira"),
                    ),
                    QuickAction(
                        ft.Icons.SHOW_CHART,
                        "Empresas da B3",
                        lambda: page.navigate("/mercado"),
                    ),
                    QuickAction(
                        ft.Icons.PERSON,
                        "Meu perfil",
                        lambda: page.navigate("/perfil"),
                    ),
                ],
            ),

            EmptyChartCard(),

            session_card,
        ],
    )

    return Screen(
        "Painel",
        body,
        tab="/painel",
        show_appbar=False,
    )