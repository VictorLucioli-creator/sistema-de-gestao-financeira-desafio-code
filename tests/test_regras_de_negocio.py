from datetime import date
from decimal import Decimal

import pytest

from app.models.transacao import Transacao
from app.models.transacao_enums import StatusTransacao, TipoTransacao
from app.repositories.transacao_repository import adicionar_transacao
from app.services.fluxo_caixa_service import fluxo_de_caixa
from app.services.transacao_service import (
    data_no_mes,
    gerar_recorrencias,
    liquidar_transacao,
    listar_vencidas,
)


def nova_transacao(tipo=TipoTransacao.DESPESA, vencimento=date(2026, 12, 10), valor="100.00"):
    return adicionar_transacao(Transacao("Conta de teste", "Teste", tipo, valor, vencimento))


def test_valor_deve_ser_positivo():
    with pytest.raises(ValueError):
        Transacao("Conta", "Teste", TipoTransacao.DESPESA, "0", date(2026, 12, 10))


def test_descricao_nao_pode_ser_vazia():
    with pytest.raises(ValueError):
        Transacao("", "Teste", TipoTransacao.DESPESA, "10", date(2026, 12, 10))


def test_liquidar_define_status_e_data():
    transacao = nova_transacao()
    liquidada = liquidar_transacao(transacao.id, date(2026, 12, 15))
    assert liquidada.status == StatusTransacao.LIQUIDADO
    assert liquidada.data_liquidacao == date(2026, 12, 15)


def test_nao_liquida_duas_vezes():
    transacao = nova_transacao()
    liquidar_transacao(transacao.id)
    with pytest.raises(ValueError):
        liquidar_transacao(transacao.id)


def test_vencidas_sao_so_pendentes_com_vencimento_anterior_a_referencia():
    vencida = nova_transacao(vencimento=date(2026, 12, 1))
    nova_transacao(vencimento=date(2026, 12, 30))
    paga = nova_transacao(vencimento=date(2026, 12, 2))
    liquidar_transacao(paga.id)
    ids = [t.id for t in listar_vencidas(date(2026, 12, 20))]
    assert ids == [vencida.id]


def test_data_no_mes_usa_ultimo_dia_em_meses_curtos():
    assert data_no_mes(2027, 2, 31) == date(2027, 2, 28)
    assert data_no_mes(2028, 2, 31) == date(2028, 2, 29)
    assert data_no_mes(2027, 3, 31) == date(2027, 3, 31)


def test_recorrencia_nao_duplica():
    args = (
        "Academia",
        "Saude",
        TipoTransacao.DESPESA,
        "99.90",
        31,
        date(2027, 1, 1),
        date(2027, 3, 1),
    )
    primeira = gerar_recorrencias(*args)
    segunda = gerar_recorrencias(*args)
    datas = [t.data_vencimento for t in primeira]
    assert datas == [date(2027, 1, 31), date(2027, 2, 28), date(2027, 3, 31)]
    assert segunda == []


def test_fluxo_de_caixa_separa_realizado_e_previsto():
    receita = nova_transacao(TipoTransacao.RECEITA, date(2026, 12, 5), "1000.00")
    despesa = nova_transacao(TipoTransacao.DESPESA, date(2026, 12, 6), "300.00")
    nova_transacao(TipoTransacao.DESPESA, date(2026, 12, 20), "200.00")
    liquidar_transacao(receita.id, date(2026, 12, 5))
    liquidar_transacao(despesa.id, date(2026, 12, 6))

    resultado = fluxo_de_caixa(date(2026, 12, 1), date(2026, 12, 31))

    assert resultado["saldo_realizado"] == Decimal("700.00")
    assert resultado["despesas_pendentes"] == Decimal("200.00")
    assert resultado["saldo_projetado"] == Decimal("500.00")