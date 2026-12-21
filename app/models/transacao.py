from datetime import date
from decimal import Decimal

from sqlalchemy import Date, Enum, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.transacao_enums import StatusTransacao, TipoTransacao


class Transacao(Base):
    __tablename__ = "transacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    descricao: Mapped[str] = mapped_column(String(200))
    categoria: Mapped[str] = mapped_column(String(50))
    tipo: Mapped[TipoTransacao] = mapped_column(Enum(TipoTransacao))
    valor: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    data_vencimento: Mapped[date] = mapped_column(Date)
    status: Mapped[StatusTransacao] = mapped_column(Enum(StatusTransacao))
    data_liquidacao: Mapped[date | None] = mapped_column(Date)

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
        