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


def atualizar_transacao(transacao):
    with SessionLocal() as sessao:
        transacao_atualizada = sessao.merge(transacao)
        sessao.commit()
        sessao.refresh(transacao_atualizada)
        return transacao_atualizada


def remover_transacao(id_transacao):
    with SessionLocal() as sessao:
        transacao = sessao.get(Transacao, id_transacao)
        if transacao is None:
            return False
        sessao.delete(transacao)
        sessao.commit()
        return True


def listar_transacoes_por_status(status):
    with SessionLocal() as sessao:
        consulta = select(Transacao).where(Transacao.status == status)
        return sessao.scalars(consulta).all()

def existe_transacao(descricao, categoria, tipo, data_vencimento):
         
         
    with SessionLocal() as sessao:
        consulta = select(Transacao).where(
            Transacao.descricao == descricao,
            Transacao.categoria == categoria,
            Transacao.tipo == tipo,
            Transacao.data_vencimento == data_vencimento,
        )
        return sessao.scalars(consulta).first() is not None
    