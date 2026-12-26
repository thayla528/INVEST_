"""Estados vazios e de erro reutilizáveis."""

from collections.abc import Callable
import flet as ft
import theme


@ft.component
def EmptyState(icon: ft.IconData, title: str, message: str, action: ft.Control | None = None):
    controls = [
        ft.Icon(icon, size=48, color=theme.CORES["neon-pink"]),
        ft.Text(title, style=theme.Text.SUBTITLE, color=theme.CORES["on-surface-strong"], text_align=ft.TextAlign.CENTER),
        ft.Text(message, style=theme.Text.BODY, color=theme.CORES["on-surface-muted"], text_align=ft.TextAlign.CENTER),
    ]
    if action:
        controls.append(action)
    return ft.Container(expand=True, alignment=ft.Alignment.CENTER, padding=theme.Space.XL, content=ft.Column(tight=True, spacing=theme.Space.M, horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=controls))


@ft.component
def LoadingState(message: str = "Carregando…"):
    return ft.Container(expand=True, alignment=ft.Alignment.CENTER, content=ft.Column(tight=True, spacing=theme.Space.M, horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=[ft.ProgressRing(), ft.Text(message, color=theme.CORES["on-surface-muted"])]))


@ft.component
def ErrorState(message: str, on_retry: Callable | None = None):
    controls = [ft.Icon(ft.Icons.ERROR_OUTLINE, size=48, color=theme.CORES["neon-pink"]), ft.Text("Não foi possível carregar", style=theme.Text.TITLE), ft.Text(message, color=theme.CORES["on-surface-muted"], text_align=ft.TextAlign.CENTER)]
    if on_retry:
        controls.append(ft.OutlinedButton(content="Tentar novamente", on_click=on_retry))
    return ft.Container(expand=True, alignment=ft.Alignment.CENTER, padding=theme.Space.XL, content=ft.Column(tight=True, spacing=theme.Space.M, horizontal_alignment=ft.CrossAxisAlignment.CENTER, controls=controls))
