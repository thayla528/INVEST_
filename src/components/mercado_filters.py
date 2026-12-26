"""Pesquisa e filtros ligados aos valores possíveis fornecidos pela API."""

import flet as ft
import theme


@ft.component
def FiltrosMercado(pesquisa: str, ordenacao: str, on_search, on_clear, on_sort):
    return ft.Container(
        padding=theme.Space.L,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline"]),
        border_radius=theme.Radius.L,
        content=ft.Column(spacing=theme.Space.M, controls=[
            ft.TextField(
                label="Pesquisar empresa ou ticker",
                hint_text="Nome ou ticker",
                value=pesquisa,
                on_change=on_search,
                prefix_icon=ft.Icons.SEARCH,
                filled=True,
                fill_color=theme.CORES["surface-input"],
                border_color=theme.CORES["outline"],
                focused_border_color=theme.CORES["neon-pink"],
                color=theme.CORES["on-surface"],
                cursor_color=theme.CORES["neon-pink"],
            ),
            ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Text("Filtros", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                    ft.TextButton(content="Limpar pesquisa", on_click=on_clear),
                ],
            ),
            ft.ResponsiveRow(spacing=theme.Space.M, run_spacing=theme.Space.M, controls=[
                ft.Dropdown(
                    col={"xs": 12, "sm": 6},
                    label="Setor",
                    value="todos",
                    options=[ft.DropdownOption(key="todos", text="Todos os setores")],
                    disabled=True,
                    border_color=theme.CORES["outline"],
                    focused_border_color=theme.CORES["neon-pink"],
                ),
                ft.Dropdown(
                    col={"xs": 12, "sm": 6},
                    label="Tipo de ação",
                    value="todos",
                    options=[ft.DropdownOption(key="todos", text="Todos os tipos")],
                    disabled=True,
                    border_color=theme.CORES["outline"],
                    focused_border_color=theme.CORES["neon-pink"],
                ),
                ft.Dropdown(
                    col={"xs": 12, "sm": 6},
                    label="Ordenar por",
                    value=ordenacao,
                    options=[ft.DropdownOption(key="nome", text="Nome: A–Z"), ft.DropdownOption(key="ticker", text="Ticker: A–Z")],
                    on_select=on_sort,
                    border_color=theme.CORES["outline"],
                    focused_border_color=theme.CORES["neon-pink"],
                ),
                ft.Dropdown(
                    col={"xs": 12, "sm": 6},
                    label="Cotação",
                    value="indisponivel",
                    options=[ft.DropdownOption(key="indisponivel", text="Ordenação por cotação indisponível")],
                    disabled=True,
                    border_color=theme.CORES["outline"],
                ),
            ]),
        ]),
    )


@ft.component
def AvisoContratoMercado():
    return ft.Container(
        padding=theme.Space.L,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline-glow"]),
        border_radius=theme.Radius.M,
        content=ft.Column(spacing=theme.Space.S, controls=[
            ft.Row(spacing=theme.Space.S, controls=[
                ft.Icon(ft.Icons.INFO_OUTLINE, color=theme.CORES["neon-pink"], size=20),
                ft.Text("Integração pendente de contrato", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
            ]),
            ft.Text("O material do backend recebido contém os modelos SQLAlchemy, mas não inclui o arquivo Flask com as rotas. Nenhuma requisição foi enviada e nenhuma empresa foi simulada.", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
            ft.Text("Lista, filtros, paginação e ordenação por cotação dependem dos parâmetros e das respostas reais do endpoint.", style=theme.Text.LABEL, color=theme.CORES["pink-pastel"]),
        ]),
    )
