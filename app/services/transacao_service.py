import calendar
from datetime import date

from app.models.transacao import Transacao
from app.models.transacao_enums import StatusTransacao
from app.repositories.transacao_repository import (
    adicionar_transacao,
    atualizar_transacao,
    buscar_transacao_por_id,
    existe_transacao,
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


def gerar_recorrencias(descricao, categoria, tipo, valor, dia_vencimento, inicio, fim):
    criadas = []
    ano, mes = inicio.year, inicio.month

    while (ano, mes) <= (fim.year, fim.month):
        data = data_no_mes(ano, mes, dia_vencimento)

        if not existe_transacao(descricao, categoria, tipo, data):
            nova = Transacao(descricao, categoria, tipo, valor, data)
            criadas.append(adicionar_transacao(nova))

        mes += 1
        if mes > 12:
            mes = 1
            ano += 1

    return criadas
