
"""Blocos visuais do painel autenticado, sem dados financeiros simulados."""

import flet as ft
import theme


NEON = "#FF00A8"
ROXO_NEON = "#D900FF"


def borda_neon(hover):
    return ft.Border.all(
        2 if hover else 1,
        NEON if hover else theme.CORES["outline"],
    )


def brilho_neon(hover):
    if not hover:
        return None

    return [
        ft.BoxShadow(
            blur_radius=20,
            spread_radius=3,
            color=NEON,
            offset=ft.Offset(0, 0),
        ),
        ft.BoxShadow(
            blur_radius=40,
            spread_radius=1,
            color=ROXO_NEON,
            offset=ft.Offset(0, 0),
        ),
    ]


@ft.component
def SectionTitle(title: str, subtitle: str | None = None):
    controls = [
        ft.Text(
            title,
            style=theme.Text.SUBTITLE,
            color=theme.CORES["on-surface-strong"],
            text_align=ft.TextAlign.CENTER,
        )
    ]

    if subtitle:
        controls.append(
            ft.Text(
                subtitle,
                style=theme.Text.LABEL,
                color=theme.CORES["on-surface-muted"],
                text_align=ft.TextAlign.CENTER,
            )
        )

    return ft.Column(
        spacing=theme.Space.XS,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        controls=controls,
    )


@ft.component
def PortfolioSummary(on_open):
    hover, set_hover = ft.use_state(False)

    def ao_passar_mouse(e):
        set_hover(str(e.data).lower() == "true")

    return ft.Container(
        padding=theme.Space.XL,
        bgcolor=theme.CORES["surface-container"],
        border=borda_neon(hover),
        border_radius=theme.Radius.L,
        shadow=brilho_neon(hover),
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=ao_passar_mouse,
        content=ft.Column(
            spacing=theme.Space.M,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(
                    ft.Icons.ACCOUNT_BALANCE_WALLET,
                    color=NEON,
                    size=24,
                ),
                ft.Text(
                    "PATRIMÔNIO TOTAL",
                    style=theme.Text.LABEL,
                    color=theme.CORES["pink-pastel"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Aguardando sua carteira",
                    style=theme.Text.TITLE,
                    color=theme.CORES["on-surface-strong"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.Text(
                    "Os valores e a rentabilidade serão carregados das rotas reais do INVEST.",
                    style=theme.Text.LABEL,
                    color=theme.CORES["on-surface-muted"],
                    text_align=ft.TextAlign.CENTER,
                ),
                ft.OutlinedButton(
                    content="Ver carteira",
                    icon=ft.Icons.ARROW_FORWARD,
                    on_click=on_open,
                ),
            ],
        ),
    )


@ft.component
def EmptyChartCard():
    hover, set_hover = ft.use_state(False)

    def ao_passar_mouse(e):
        set_hover(str(e.data).lower() == "true")

    return ft.Container(
        padding=theme.Space.L,
        bgcolor=theme.CORES["surface-container"],
        border=borda_neon(hover),
        border_radius=theme.Radius.M,
        shadow=brilho_neon(hover),
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=ao_passar_mouse,
        content=ft.Column(
            spacing=theme.Space.M,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                SectionTitle(
                    "Evolução patrimonial",
                    "A visualização será baseada no histórico real da carteira.",
                ),
                ft.Container(
                    height=112,
                    alignment=ft.Alignment.CENTER,
                    border=ft.Border.all(1, theme.CORES["outline"]),
                    border_radius=theme.Radius.S,
                    content=ft.Column(
                        tight=True,
                        spacing=theme.Space.S,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.ANALYTICS,
                                color=NEON,
                                size=24,
                            ),
                            ft.Text(
                                "Sem dados de histórico",
                                style=theme.Text.LABEL,
                                color=theme.CORES["on-surface-muted"],
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )


@ft.component
def QuickAction(icon: ft.IconData, label: str, on_click):
    hover, set_hover = ft.use_state(False)

    def ao_passar_mouse(e):
        set_hover(str(e.data).lower() == "true")

    return ft.Container(
        expand=True,
        padding=theme.Space.M,
        bgcolor=theme.CORES["surface-container"],
        border=borda_neon(hover),
        border_radius=theme.Radius.M,
        shadow=brilho_neon(hover),
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=ao_passar_mouse,
        on_click=on_click,
        content=ft.Column(
            tight=True,
            spacing=theme.Space.S,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Icon(icon, color=NEON, size=22),
                ft.Text(
                    label,
                    style=theme.Text.LABEL,
                    color=theme.CORES["on-surface"],
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )
