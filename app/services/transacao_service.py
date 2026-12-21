import calendar
from datetime import date

from app.models.transacao_enums import StatusTransacao
from app.repositories.transacao_repository import (
    atualizar_transacao,
    buscar_transacao_por_id,
    listar_transacoes_por_status,
)


def liquidar_transacao(id_transacao, data_liquidacao=None):
    transacao = buscar_transacao_por_id(id_transacao)

    if transacao is None:
        raise ValueError("Transação não encontrada")

    if transacao.status != StatusTransacao.PENDENTE:
        raise ValueError("Só é possível liquidar transações pendentes")

    transacao.status = StatusTransacao.LIQUIDADO
    transacao.data_liquidacao = data_liquidacao or date.today()
    return atualizar_transacao(transacao)


def listar_pendentes():
    return listar_transacoes_por_status(StatusTransacao.PENDENTE)


def listar_liquidadas():
    return listar_transacoes_por_status(StatusTransacao.LIQUIDADO)


def listar_vencidas(data_referencia=None):
    data_referencia = data_referencia or date.today()
    pendentes = listar_transacoes_por_status(StatusTransacao.PENDENTE)
    return [t for t in pendentes if t.data_vencimento < data_referencia]


def data_no_mes(ano, mes, dia):
    ultimo_dia = calendar.monthrange(ano, mes)[1]
    return date(ano, mes, min(dia, ultimo_dia))
