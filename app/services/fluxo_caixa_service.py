from decimal import Decimal

from app.models.transacao_enums import StatusTransacao, TipoTransacao
from app.repositories.transacao_repository import listar_transacoes_por_status


def somar_por_tipo(transacoes, tipo):
    return sum((t.valor for t in transacoes if t.tipo == tipo), Decimal("0"))


def fluxo_de_caixa(inicio, fim):
    liquidadas = [
        t
        for t in listar_transacoes_por_status(StatusTransacao.LIQUIDADO)
        if inicio <= t.data_liquidacao <= fim
    ]
    pendentes = [
        t
        for t in listar_transacoes_por_status(StatusTransacao.PENDENTE)
        if inicio <= t.data_vencimento <= fim
    ]

    receitas_liquidadas = somar_por_tipo(liquidadas, TipoTransacao.RECEITA)
    despesas_liquidadas = somar_por_tipo(liquidadas, TipoTransacao.DESPESA)
    receitas_pendentes = somar_por_tipo(pendentes, TipoTransacao.RECEITA)
    despesas_pendentes = somar_por_tipo(pendentes, TipoTransacao.DESPESA)

    saldo_realizado = receitas_liquidadas - despesas_liquidadas
    saldo_projetado = saldo_realizado + receitas_pendentes - despesas_pendentes

    return {
        "receitas_liquidadas": receitas_liquidadas,
        "despesas_liquidadas": despesas_liquidadas,
        "saldo_realizado": saldo_realizado,
        "receitas_pendentes": receitas_pendentes,
        "despesas_pendentes": despesas_pendentes,
        "saldo_projetado": saldo_projetado,
    }


def totais_por_categoria(inicio, fim):
    totais = {}

    for t in listar_transacoes_por_status(StatusTransacao.LIQUIDADO):
        if not inicio <= t.data_liquidacao <= fim:
            continue

        valor = t.valor if t.tipo == TipoTransacao.RECEITA else -t.valor
        totais[t.categoria] = totais.get(t.categoria, Decimal("0")) + valor

    return totais
