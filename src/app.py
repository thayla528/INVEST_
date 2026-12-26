"""Rotas e estado responsivo global, mantendo os fluxos existentes do INVEST."""

import flet as ft
import theme
from components.auth_context import AuthContext
from components.screen import CompactContext
from screens.cadastro import CadastroScreen
from screens.carteira import CarteiraScreen
from screens.dashboard import DashboardScreen
from screens.esqueci_senha import EsqueciSenhaScreen
from screens.home import HomeScreen
from screens.login import LoginScreen
from screens.mercado import MercadoScreen
from screens.nova_senha import NovaSenhaScreen
from screens.perfil import PerfilScreen

ROUTES = [
    ft.Route(component=HomeScreen),
    ft.Route(path="/login", component=LoginScreen),
    ft.Route(path="/cadastro", component=CadastroScreen),
    ft.Route(path="/esqueci-senha", component=EsqueciSenhaScreen),
    ft.Route(path="/nova-senha", component=NovaSenhaScreen),
    ft.Route(path="/painel", component=DashboardScreen),
    ft.Route(path="/carteira", component=CarteiraScreen),
    ft.Route(path="/mercado", component=MercadoScreen),
    ft.Route(path="/perfil", component=PerfilScreen),
]


def is_compact(width) -> bool:
    return not width or width < theme.COMPACT_BREAKPOINT


@ft.component
def App():
    page = ft.context.page
    compact, set_compact = ft.use_state(lambda: is_compact(page.width))
    auth, set_auth = ft.use_state(lambda: {"access_token": None})

    def watch_width():
        def on_resize(e):
            set_compact(is_compact(e.width))

        page.on_resize = on_resize
        return lambda: setattr(page, "on_resize", None)

    ft.use_effect(watch_width, [])
    return AuthContext(
        (auth, set_auth),
        lambda: CompactContext(compact, lambda: ft.Router(ROUTES, manage_views=True)),
    )
