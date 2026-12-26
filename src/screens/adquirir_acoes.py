"""Fluxo de formulário e revisão, sem transmitir uma operação não validada."""

from datetime import datetime
from decimal import Decimal, InvalidOperation

import flet as ft
from components.compra_card import FormularioAcao, RevisaoAcao
from components.screen import Screen


def _parse_quantidade(valor: str) -> Decimal | None:
    normalizado = (valor or "").strip().replace(" ", "")
    if not normalizado:
        return None
    if "," in normalizado:
        normalizado = normalizado.replace(".", "").replace(",", ".")
    try:
        quantidade = Decimal(normalizado)
    except InvalidOperation:
        return None
    return quantidade if quantidade > 0 else None


@ft.component
def AdquirirAcoesScreen():
    page = ft.context.page
    empresa_id = ft.use_route_params().get("empresa_id", "")
    quantidade, set_quantidade = ft.use_state("")
    lote, set_lote = ft.use_state("")
    data_compra, set_data_compra = ft.use_state(None)
    revisar, set_revisar = ft.use_state(False)
    data_picker_aberto, set_data_picker_aberto = ft.use_state(False)

    def selecionar_data(event):
        set_data_compra(event.control.value)
        set_data_picker_aberto(False)

    def voltar_detalhe():
        page.navigate(f"/mercado/empresas/{empresa_id}")

    data_label = data_compra.strftime("Data da compra: %d/%m/%Y") if data_compra else "Selecionar data da compra"
    quantidade_num = _parse_quantidade(quantidade)
    try:
        lote_num = Decimal(lote.replace(",", ".")) if lote.strip() else None
    except InvalidOperation:
        lote_num = None
    pode_revisar = bool(quantidade_num and lote_num and lote_num > 0 and data_compra)

    picker = ft.DatePicker(
        value=None,
        current_date=datetime.now(),
        first_date=datetime(2000, 1, 1),
        last_date=datetime.now(),
        help_text="Data da compra",
        cancel_text="Cancelar",
        confirm_text="Selecionar",
        on_change=selecionar_data,
    )
    ft.use_dialog(picker if data_picker_aberto else None)

    if revisar:
        body = RevisaoAcao(empresa_id, quantidade, lote, data_label.replace("Data da compra: ", ""), lambda: set_revisar(False))
    else:
        body = FormularioAcao(
            empresa_id,
            quantidade,
            lambda event: set_quantidade(event.control.value or ""),
            lote,
            lambda event: set_lote(event.control.value or ""),
            data_label,
            lambda: set_data_picker_aberto(True),
            lambda: set_revisar(True),
            pode_revisar,
            voltar_detalhe,
        )
    return Screen("Aquisição de ações", body, show_appbar=True)
