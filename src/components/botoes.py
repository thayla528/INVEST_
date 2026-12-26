"""Botões reutilizáveis com cores oficiais do INVEST."""

from collections.abc import Callable
import flet as ft
import theme


def botao_principal(texto: str, on_click: Callable, *, icone=None, expand=False):
    return ft.FilledButton(
        content=texto,
        icon=icone,
        on_click=on_click,
        expand=expand,
        style=ft.ButtonStyle(
            bgcolor=theme.CORES["primary"],
            color=theme.CORES["on-primary"],
            padding=ft.Padding.symmetric(horizontal=theme.Space.XL, vertical=theme.Space.M),
            text_style=ft.TextStyle(font_family="Inter", weight=ft.FontWeight.W_600),
        ),
    )


def botao_secundario(texto: str, on_click: Callable, *, expand=False):
    return ft.OutlinedButton(
        content=texto,
        on_click=on_click,
        expand=expand,
        style=ft.ButtonStyle(
            color=theme.CORES["on-surface"],
            side=ft.BorderSide(1, theme.CORES["outline"]),
            padding=ft.Padding.symmetric(horizontal=theme.Space.L, vertical=theme.Space.M),
        ),
    )
