from sqlalchemy import select

from app.database import SessionLocal
from app.models.transacao import Transacao


def adicionar_transacao(transacao):
    with SessionLocal() as sessao:
        sessao.add(transacao)
        sessao.commit()
        sessao.refresh(transacao)
        return transacao


def buscar_transacao_por_id(id_transacao):
    with SessionLocal() as sessao:
        return sessao.get(Transacao, id_transacao)


def listar_transacoes():
    with SessionLocal() as sessao:
        return sessao.scalars(select(Transacao)).all()
    
    