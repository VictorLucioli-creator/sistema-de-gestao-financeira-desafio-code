from datetime import date

from app.models.transacao_enums import StatusTransacao
from app.repositories.transacao_repository import (
    atualizar_transacao,
    buscar_transacao_por_id,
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