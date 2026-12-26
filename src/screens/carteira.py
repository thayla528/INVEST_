"""Área de carteira preparada sem mockar ativos ou valores."""

import flet as ft
import theme

from components.botoes import botao_secundario
from components.screen import Screen
from components.states import EmptyState


@ft.component
def CarteiraScreen():
    page = ft.context.page

    body = ft.Column(
        expand=True,
        spacing=theme.Space.L,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            EmptyState(
                ft.Icons.ACCOUNT_BALANCE_WALLET,
                "Sua carteira será exibida aqui",
                "A prévia não cria nem simula ativos. A tela será ligada aos modelos e às rotas reais do backend, sem banco de dados paralelo.",
                botao_secundario(
                    "Voltar à visão geral",
                    lambda: page.navigate("/painel"),
                ),
            ),
        ],
    )

    return Screen("Carteira", body, tab="/carteira")