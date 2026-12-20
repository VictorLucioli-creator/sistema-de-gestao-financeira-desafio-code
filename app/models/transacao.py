from datetime import date
from decimal import Decimal

from app.models.transacao_enums import StatusTransacao, TipoTransacao


class Transacao:
    def __init__(self, id, descricao, categoria, tipo, valor, data_vencimento):
        self.id = id
        self.descricao = descricao
        self.categoria = categoria
        self.tipo = tipo
        self.valor = Decimal(valor)
        self.data_vencimento = data_vencimento
        self.status = StatusTransacao.PENDENTE
        self.data_liquidacao = None
        if self.valor <= 0:
            raise ValueError("O valor da transação deve ser positivo")

        if not self.descricao:
            raise ValueError("A descrição da transação não pode ser vazia")
        
        