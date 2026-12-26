"""Card compacto para indicadores financeiros da empresa."""

import flet as ft
import theme


@ft.component
def IndicadorCard(rotulo: str, valor: str, icone: ft.IconData):
    return ft.Container(
        col={"xs": 6, "sm": 4, "lg": 3},
        padding=theme.Space.M,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline-glow"]),
        border_radius=theme.Radius.M,
        content=ft.Column(
            spacing=theme.Space.S,
            controls=[
                ft.Icon(icone, color=theme.CORES["neon-pink"], size=20),
                ft.Text(rotulo, style=theme.Text.CAPTION, color=theme.CORES["on-surface-muted"], max_lines=2),
                ft.Text(valor or "Não disponível", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"], max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
            ],
        ),
    )
