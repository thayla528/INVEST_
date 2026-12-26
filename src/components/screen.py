"""Shell responsivo comum: safe area, barra de abas e largura máxima."""

from collections.abc import Callable
from dataclasses import dataclass

import flet as ft
import theme

CompactContext = ft.create_context(True)


@dataclass(frozen=True)
class Tab:
    path: str
    label: str
    icon: ft.IconData
    selected_icon: ft.IconData


TABS = [
    Tab("/painel", "Painel", ft.Icons.HOME_OUTLINED, ft.Icons.HOME),
    Tab("/carteira", "Carteira", ft.Icons.ACCOUNT_BALANCE_WALLET_OUTLINED, ft.Icons.ACCOUNT_BALANCE_WALLET),
    Tab("/mercado", "Mercado", ft.Icons.SHOW_CHART_OUTLINED, ft.Icons.SHOW_CHART),
    Tab("/perfil", "Perfil", ft.Icons.PERSON_OUTLINED, ft.Icons.PERSON),
]


@dataclass(frozen=True)
class PrimaryAction:
    label: str
    icon: ft.IconData
    on_click: Callable


@ft.component
def Screen(
    title: str,
    body: ft.Control,
    *,
    tab: str | None = None,
    actions: list[ft.Control] | None = None,
    primary: PrimaryAction | None = None,
    modal: bool = False,
    show_appbar: bool = True,
):
    compact = ft.use_context(CompactContext)
    page = ft.context.page
    tab_index = next((i for i, item in enumerate(TABS) if item.path == tab), None)
    show_tabs = tab_index is not None

    def go_to_tab(e):
        page.navigate(TABS[e.control.selected_index].path)

    content = ft.SafeArea(
        expand=True,
        content=ft.Container(
            expand=True,
            alignment=ft.Alignment.TOP_CENTER,
            padding=ft.Padding.symmetric(horizontal=theme.Space.L),
            content=ft.Container(
                content=body,
                max_width=theme.MAX_CONTENT_WIDTH,
                expand=True,
            ),
        ),
    )
    bar_actions = list(actions or [])
    if primary and not compact:
        bar_actions.append(
            ft.FilledButton(content=primary.label, icon=primary.icon, on_click=primary.on_click)
        )

    return ft.View(
        route=ft.use_view_path(),
        can_pop=True,
        fullscreen_dialog=modal,
        padding=0,
        spacing=0,
        bgcolor=theme.CORES["surface"],
        appbar=(
            ft.AppBar(
                title=ft.Text(title, color=theme.CORES["on-surface-strong"]),
                bgcolor=theme.CORES["surface"],
                actions=bar_actions,
            )
            if show_appbar
            else None
        ),
        navigation_bar=(
            ft.NavigationBar(
                selected_index=tab_index,
                bgcolor=theme.CORES["surface-container"],
                destinations=[
                    ft.NavigationBarDestination(
                        icon=item.icon,
                        selected_icon=item.selected_icon,
                        label=item.label,
                    )
                    for item in TABS
                ],
                on_change=go_to_tab,
            )
            if show_tabs and compact
            else None
        ),
        controls=[content],
    )
