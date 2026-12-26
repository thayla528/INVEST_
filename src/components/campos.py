"""Campos compartilhados para os formulários existentes."""

from collections.abc import Callable
import flet as ft
import theme


def campo_texto(
    rotulo: str,
    valor: str,
    on_change: Callable,
    *,
    erro: str | None = None,
    senha: bool = False,
    teclado=ft.KeyboardType.TEXT,
    autofocus: bool = False,
    col=None,
):
    return ft.TextField(
        label=rotulo,
        value=valor,
        on_change=on_change,
        error=erro,
        password=senha,
        can_reveal_password=senha,
        keyboard_type=teclado,
        autofocus=autofocus,
        col=col,
        filled=True,
        fill_color=theme.CORES["surface-input"],
        color=theme.CORES["on-surface"],
        cursor_color=theme.CORES["neon-pink"],
        focused_border_color=theme.CORES["outline-glow"],
        border_color=theme.CORES["outline"],
        border_radius=theme.Radius.S,
        content_padding=ft.Padding.symmetric(horizontal=theme.Space.M, vertical=theme.Space.L),
        text_style=ft.TextStyle(font_family="Inter", size=14),
        label_style=ft.TextStyle(font_family="Inter", size=13),
    )
