"""Blocos de formulário e revisão para o futuro registro de ações."""

import flet as ft
import theme


@ft.component
def FormularioAcao(
    empresa_id: str,
    quantidade: str,
    on_quantidade,
    lote: str,
    on_lote,
    data_label: str,
    on_pick_date,
    on_review,
    can_review: bool,
    on_back,
):
    return ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=theme.Space.L, controls=[
        ft.TextButton(content="Voltar aos detalhes", icon=ft.Icons.ARROW_BACK, on_click=on_back),
        ft.Container(
            padding=theme.Space.L,
            bgcolor=theme.CORES["surface-container"],
            border=ft.Border.all(1, theme.CORES["outline-glow"]),
            border_radius=theme.Radius.L,
            content=ft.Column(spacing=theme.Space.M, controls=[
                ft.Text("Aquisição de ações", style=theme.Text.TITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text(f"Empresa selecionada: aguardando dados reais (ID {empresa_id or 'não informado'})", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
                ft.TextField(label="Ticker", value="Não disponível", read_only=True, filled=True, fill_color=theme.CORES["surface-input"]),
                ft.TextField(label="Cotação atual", value="Não disponível", read_only=True, filled=True, fill_color=theme.CORES["surface-input"]),
                ft.TextField(
                    label="Quantidade de ações",
                    value=quantidade,
                    on_change=on_quantidade,
                    keyboard_type=ft.KeyboardType.NUMBER,
                    hint_text="Informe a quantidade",
                    filled=True,
                    fill_color=theme.CORES["surface-input"],
                    border_color=theme.CORES["outline"],
                    focused_border_color=theme.CORES["neon-pink"],
                ),
                ft.TextField(label="Preço por ação", value="Preenchido pela cotação real quando integrada", read_only=True, filled=True, fill_color=theme.CORES["surface-input"]),
                ft.TextField(
                    label="Lote",
                    value=lote,
                    on_change=on_lote,
                    keyboard_type=ft.KeyboardType.NUMBER,
                    hint_text="Informe o lote conforme o contrato da API",
                    filled=True,
                    fill_color=theme.CORES["surface-input"],
                    border_color=theme.CORES["outline"],
                    focused_border_color=theme.CORES["neon-pink"],
                ),
                ft.Text("Tipo de operação: não definido no contrato de API recebido.", style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
                ft.OutlinedButton(
                    content=data_label,
                    icon=ft.Icons.CALENDAR_MONTH,
                    on_click=on_pick_date,
                    style=ft.ButtonStyle(color=theme.CORES["pink-pastel"], side=ft.BorderSide(1, theme.CORES["outline-glow"])),
                ),
            ]),
        ),
        ft.Container(
            padding=theme.Space.L,
            bgcolor=theme.CORES["surface-container"],
            border=ft.Border.all(1.5, theme.CORES["neon-pink"]),
            border_radius=theme.Radius.L,
            content=ft.Column(spacing=theme.Space.S, controls=[
                ft.Text("Resumo estimado", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text(f"Quantidade informada: {quantidade.strip() or '—'}", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Text("Preço unitário: Não disponível", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
                ft.Text("Valor total = quantidade × preço por ação", style=theme.Text.LABEL, color=theme.CORES["pink-pastel"]),
                ft.Text("Valor total estimado: Não disponível sem cotação da API", style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text("Custos e valor final: não disponíveis no contrato recebido.", style=theme.Text.CAPTION, color=theme.CORES["on-surface-muted"]),
            ]),
        ),
        ft.FilledButton(content="Revisar operação", icon=ft.Icons.ARROW_FORWARD, on_click=on_review, disabled=not can_review, expand=True, bgcolor=theme.CORES["neon-pink"], color=theme.CORES["on-primary"]),
        ft.Text("O preço é somente leitura e não é preenchido com valor digitado. Após receber as rotas reais, a cotação e o registro usarão o JWT da sessão.", style=theme.Text.CAPTION, color=theme.CORES["on-surface-muted"]),
    ])


@ft.component
def RevisaoAcao(empresa_id: str, quantidade: str, lote: str, data_label: str, on_edit):
    return ft.Column(expand=True, scroll=ft.ScrollMode.AUTO, spacing=theme.Space.L, controls=[
        ft.TextButton(content="Voltar e editar", icon=ft.Icons.ARROW_BACK, on_click=on_edit),
        ft.Container(
            padding=theme.Space.L,
            bgcolor=theme.CORES["surface-container"],
            border=ft.Border.all(1.5, theme.CORES["neon-pink"]),
            border_radius=theme.Radius.L,
            content=ft.Column(spacing=theme.Space.M, controls=[
                ft.Text("Revisão da operação", style=theme.Text.TITLE, color=theme.CORES["on-surface-strong"]),
                ft.Text(f"Empresa: dados não carregados (ID {empresa_id or 'não informado'})", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Text("Ticker: Não disponível", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Text(f"Quantidade: {quantidade.strip() or 'Não informada'}", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Text("Preço unitário: Não disponível — cotação real não conectada", style=theme.Text.BODY, color=theme.CORES["on-surface-muted"]),
                ft.Text(f"Lote: {lote.strip() or 'Não informado'}", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Text(f"Data da compra: {data_label}", style=theme.Text.BODY, color=theme.CORES["on-surface"]),
                ft.Divider(color=theme.CORES["outline"]),
                ft.Text("Valor total estimado: Não disponível", style=theme.Text.SUBTITLE, color=theme.CORES["pink-pastel"]),
                ft.Text("Custos adicionais: Não disponíveis", style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
            ]),
        ),
        ft.Container(
            padding=theme.Space.M,
            border=ft.Border.all(1, theme.CORES["outline"]),
            border_radius=theme.Radius.M,
            content=ft.Text("A confirmação permanece desabilitada. O material enviado não contém endpoint de registro de investimento nem contrato de cotação; não existe execução de ordem na B3 nesta etapa.", style=theme.Text.LABEL, color=theme.CORES["on-surface-muted"]),
        ),
        ft.FilledButton(content="Confirmar compra", icon=ft.Icons.LOCK_OUTLINE, disabled=True, expand=True, bgcolor=theme.CORES["neon-pink"], color=theme.CORES["on-primary"]),
    ])
