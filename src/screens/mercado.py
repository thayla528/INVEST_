"""Área de empresas da B3 sem cotações artificiais ou rotas presumidas."""

import flet as ft
import theme
import asyncio

from components.screen import Screen
from components.states import EmptyState


@ft.component
def MercadoScreen():

    # CORES: NEON
    neon = "#FF168B"
    roxo_neon = "#B000FF"
    rosa_claro = "#FF2BD6"

    # ANIMAÇÃO: BRILHO PULSANTE
    brilho, set_brilho = ft.use_state(False)

    async def pulsar_slogan():
        while True:
            await asyncio.sleep(2)
            set_brilho(True)
            await asyncio.sleep(2)
            set_brilho(False)

    ft.use_effect(
        lambda: asyncio.create_task(pulsar_slogan()),
        [],
    )

    # SLOGAN: CÍRCULO COM DEGRADÊ E BRILHO
    slogan = ft.Container(
        width=260,
        height=260,
        alignment=ft.Alignment.CENTER,
        border_radius=130,
        margin=ft.Margin.only(top=35),
        gradient=ft.RadialGradient(
            center=ft.Alignment.CENTER,
            radius=0.9,
            colors=[
                "#250018",
                "#65003D",
                "#B00070",
                "#FF168B",
            ],
        ),
        shadow=[
            ft.BoxShadow(
                blur_radius=35 if brilho else 15,
                spread_radius=3 if brilho else 1,
                color=rosa_claro if brilho else neon,
                offset=ft.Offset(0, 0),
            ),
            ft.BoxShadow(
                blur_radius=55 if brilho else 20,
                spread_radius=3 if brilho else 1,
                color=roxo_neon,
                offset=ft.Offset(0, 0),
            ),
        ],
        animate=ft.Animation(
            2000,
            ft.AnimationCurve.EASE_IN_OUT,
        ),
        content=ft.Image(
            src="images/Í Neon com Gráfico de Crescimento.png",
            width=210,
        ),
    )

    # TÍTULO: EMPRESAS DA B3
    titulo = ft.Column(
        spacing=theme.Space.XS,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Text(
                "Empresas da B3",
                style=theme.Text.TITLE,
                color=neon,
                text_align=ft.TextAlign.CENTER,
            ),
            ft.Text(
                "Explore empresas, cotações e indicadores financeiros.",
                style=theme.Text.BODY,
                color=theme.CORES["on-surface-muted"],
                text_align=ft.TextAlign.CENTER,
            ),
        ],
    )

    # ESTADO: AGUARDANDO DADOS REAIS
    estado = EmptyState(
        ft.Icons.SHOW_CHART,
        "Empresas e cotações",
        "A área está pronta para receber empresas, cotações e indicadores das rotas reais do INVEST. Nenhuma cotação fictícia é exibida.",
    )

    # CONTEÚDO: TELA PRINCIPAL
    body = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=theme.Space.L,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            slogan,
            titulo,
            estado,
        ],
    )

    return Screen(
        "Empresas da B3",
        body,
        tab="/mercado",
    )