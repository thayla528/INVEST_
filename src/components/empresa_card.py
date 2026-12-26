"""Card reutilizável para uma empresa carregada de uma resposta real da API."""

import flet as ft
import theme


@ft.component
def EmpresaCard(
    nome: str,
    ticker: str,
    setor: str | None,
    tipo_acao: str | None,
    cotacao: str | None,
    variacao: str | None,
    atualizado_em: str | None,
    on_details,
):
    hover, set_hover = ft.use_state(False)
    glow = [
        ft.BoxShadow(
            blur_radius=22,
            spread_radius=1,
            color=theme.CORES["neon-pink"],
            offset=ft.Offset(0, 0),
        ),
        ft.BoxShadow(
            blur_radius=34,
            spread_radius=0,
            color=theme.CORES["purple-neon"],
            offset=ft.Offset(0, 0),
        ),
    ]

    def on_hover(event):
        set_hover(bool(event.data))

    def info_line(label: str, value: str | None):
        return ft.Row(
            spacing=theme.Space.S,
            controls=[
                ft.Text(label, style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
                ft.Text(value or "Não disponível", style=theme.Text.LABEL, color=theme.CORES["on-surface"]),
            ],
        )

    return ft.Container(
        col={"xs": 12, "sm": 6, "lg": 4},
        padding=theme.Space.L,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1.5 if hover else 1, theme.CORES["neon-pink"] if hover else theme.CORES["outline-glow"]),
        border_radius=theme.Radius.L,
        shadow=glow if hover else None,
        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
        on_hover=on_hover,
        content=ft.Column(
            spacing=theme.Space.M,
            controls=[
                ft.Row(
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=theme.Space.M,
                    controls=[
                        ft.Container(
                            width=44,
                            height=44,
                            alignment=ft.Alignment.CENTER,
                            bgcolor=theme.CORES["surface-input"],
                            border=ft.Border.all(1, theme.CORES["outline-glow"]),
                            border_radius=theme.Radius.M,
                            content=ft.Icon(ft.Icons.SHOW_CHART, color=theme.CORES["neon-pink"], size=22),
                        ),
                        ft.Column(
                            expand=True,
                            spacing=theme.Space.XS,
                            controls=[
                                ft.Text(nome, style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"], max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                                ft.Text(ticker, style=theme.Text.LABEL, color=theme.CORES["neon-pink"]),
                            ],
                        ),
                    ],
                ),
                ft.Divider(color=theme.CORES["outline"], thickness=1),
                info_line("Setor", setor),
                info_line("Tipo", tipo_acao),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text("Cotação", style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
                        ft.Text(cotacao or "Não disponível", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                    ],
                ),
                ft.Text(variacao or "Variação não disponível", style=theme.Text.CAPTION, color=theme.CORES["on-surface-muted"]),
                ft.Text(
                    f"Atualização: {atualizado_em or 'Não disponível'}",
                    style=theme.Text.CAPTION,
                    color=theme.CORES["on-surface-muted"],
                ),
                ft.OutlinedButton(
                    content="Ver detalhes",
                    icon=ft.Icons.ARROW_FORWARD,
                    on_click=on_details,
                    expand=True,
                    style=ft.ButtonStyle(
                        color=theme.CORES["pink-pastel"],
                        side=ft.BorderSide(1, theme.CORES["neon-pink"]),
                        shape=ft.RoundedRectangleBorder(radius=theme.Radius.M),
                        animation_duration=300,
                    ),
                ),
            ],
        ),
    )
