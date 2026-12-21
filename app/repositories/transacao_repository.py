from app.database import SessionLocal
from app.models.transacao import Transacao


def adicionar_transacao(transacao):
    with SessionLocal() as sessao:
        sessao.add(transacao)
        sessao.commit()
        sessao.refresh(transacao)
        return transacao
    