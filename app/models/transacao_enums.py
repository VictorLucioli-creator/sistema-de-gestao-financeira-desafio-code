from enum import Enum


class StatusTransacao(Enum):
    PENDENTE = "pendente"
    LIQUIDADO = "liquidado"
    CANCELADO = "cancelado"


class TipoTransacao(Enum):
    RECEITA = "receita"
    DESPESA = "despesa"