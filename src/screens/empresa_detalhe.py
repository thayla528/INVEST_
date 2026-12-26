"""Tela de detalhe preparada para os campos do modelo Empresa e Cotacao."""

import flet as ft
import theme
from components.indicador_card import IndicadorCard
from components.screen import Screen


@ft.component
def EmpresaDetalheScreen():
    page = ft.context.page
    route_params = ft.use_route_params()
    empresa_id = route_params.get("empresa_id", "")

    def voltar_ao_mercado():
        page.navigate("/mercado")

    def adquirir_acoes():
        page.navigate(f"/mercado/empresas/{empresa_id}/adquirir")

    identificacao = ft.Container(
        padding=theme.Space.L,
        bgcolor=theme.CORES["surface-container"],
        border=ft.Border.all(1, theme.CORES["outline-glow"]),
        border_radius=theme.Radius.L,
        content=ft.Column(
            spacing=theme.Space.M,
            controls=[
                ft.Text("IDENTIFICAÇÃO", style=theme.Text.LABEL, color=theme.CORES["pink-pastel"]),
                ft.Text("Dados da empresa ainda não carregados", style=theme.Text.TITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text(f"ID solicitado: {empresa_id or 'não informado'}", style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
                ft.Text("Ticker, setor, tipo de ação e data de atualização serão preenchidos a partir da resposta real da API.", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
            ],
        ),
    )

    indicadores = [
        ("Valor de mercado", ft.Icons.ACCOUNT_BALANCE),
        ("Patrimônio", ft.Icons.ACCOUNT_BALANCE_WALLET),
        ("Ativos", ft.Icons.INVENTORY_2),
        ("Lucro líquido", ft.Icons.TRENDING_UP),
        ("Dividendos 12m", ft.Icons.PAID),
        ("Payout", ft.Icons.PERCENT),
        ("Dividend Yield (DY)", ft.Icons.PERCENT),
        ("ROE", ft.Icons.ANALYTICS),
        ("ROA", ft.Icons.ANALYTICS),
        ("ROIC", ft.Icons.ANALYTICS),
        ("Dívida", ft.Icons.ACCOUNT_BALANCE),
    ]
    indicadores_grid = ft.ResponsiveRow(
        spacing=theme.Space.M,
        run_spacing=theme.Space.M,
        controls=[IndicadorCard(nome, "Não disponível", icone) for nome, icone in indicadores],
    )

    cotacoes = ft.ResponsiveRow(
        spacing=theme.Space.M,
        run_spacing=theme.Space.M,
        controls=[
            IndicadorCard("Abertura", "Não disponível", ft.Icons.SHOW_CHART),
            IndicadorCard("Fechamento", "Não disponível", ft.Icons.SHOW_CHART),
            IndicadorCard("Máxima", "Não disponível", ft.Icons.TRENDING_UP),
            IndicadorCard("Mínima", "Não disponível", ft.Icons.SHOW_CHART),
            IndicadorCard("Volume negociado", "Não disponível", ft.Icons.ANALYTICS),
            IndicadorCard("Última cotação", "Não disponível", ft.Icons.UPDATE),
        ],
    )

    corpo = ft.Column(
        expand=True,
        scroll=ft.ScrollMode.AUTO,
        spacing=theme.Space.L,
        controls=[
            ft.TextButton(content="Voltar ao mercado", icon=ft.Icons.ARROW_BACK, on_click=voltar_ao_mercado),
            identificacao,
            ft.FilledButton(
                content="Adquirir ações",
                icon=ft.Icons.ADD,
                on_click=adquirir_acoes,
                expand=True,
                bgcolor=theme.CORES["neon-pink"],
                color=theme.CORES["on-primary"],
            ),
            ft.Text("Cotações", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
            cotacoes,
            ft.Text("Indicadores financeiros", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
            indicadores_grid,
            ft.Container(
                padding=theme.Space.L,
                bgcolor=theme.CORES["surface-container"],
                border=ft.Border.all(1, theme.CORES["outline"]),
                border_radius=theme.Radius.M,
                content=ft.Column(spacing=theme.Space.S, controls=[
                    ft.Text("Relatório da empresa", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                    ft.Text("Não disponível até a resposta real do endpoint de empresas.", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
                ]),
            ),
            ft.Text(
                "O arquivo Flask com os endpoints não foi incluído no material recebido. Os campos seguem o modelo SQLAlchemy compartilhado; nenhum dado, cotação ou relatório foi inventado.",
                style=theme.Text.CAPTION,
                color=theme.CORES["pink-pastel"],
            ),
        ],
    )
    return Screen("Detalhes da empresa", corpo, show_appbar=True)
