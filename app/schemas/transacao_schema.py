from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.models.transacao_enums import StatusTransacao, TipoTransacao


class TransacaoEntrada(BaseModel):
    descricao: str = Field(min_length=1, max_length=200)
    categoria: str = Field(min_length=1, max_length=50)
    tipo: TipoTransacao
    valor: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    data_vencimento: date


class TransacaoSaida(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    descricao: str
    categoria: str
    tipo: TipoTransacao
    valor: Decimal
    data_vencimento: date
    status: StatusTransacao
    data_liquidacao: date | None


class RecorrenciaEntrada(BaseModel):
    descricao: str = Field(min_length=1, max_length=200)
    categoria: str = Field(min_length=1, max_length=50)
    tipo: TipoTransacao
    valor: Decimal = Field(gt=0, max_digits=12, decimal_places=2)
    dia_vencimento: int = Field(ge=1, le=31)
    inicio: date
    fim: date