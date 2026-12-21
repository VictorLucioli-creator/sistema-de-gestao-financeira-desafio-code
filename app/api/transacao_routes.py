from datetime import date

from fastapi import APIRouter, HTTPException

from app.models.transacao import Transacao
from app.repositories.transacao_repository import (
    adicionar_transacao,
    atualizar_transacao,
    buscar_transacao_por_id,
    listar_transacoes,
    remover_transacao,
)
from app.schemas.transacao_schema import (
    RecorrenciaEntrada,
    TransacaoEntrada,
    TransacaoSaida,
)
from app.services.transacao_service import (
    gerar_recorrencias,
    liquidar_transacao,
    listar_liquidadas,
    listar_pendentes,
    listar_vencidas,
)

router = APIRouter(prefix="/transacoes", tags=["transacoes"])


def erro_http(erro):
    codigo = 404 if "não encontrada" in str(erro) else 400
    return HTTPException(status_code=codigo, detail=str(erro))


@router.post("", response_model=TransacaoSaida, status_code=201)
def criar(dados: TransacaoEntrada):
    try:
        transacao = Transacao(**dados.model_dump())
    except ValueError as erro:
        raise erro_http(erro)
    return adicionar_transacao(transacao)


@router.get("", response_model=list[TransacaoSaida])
def listar():
    return listar_transacoes()


@router.get("/pendentes", response_model=list[TransacaoSaida])
def pendentes():
    return listar_pendentes()


@router.get("/liquidadas", response_model=list[TransacaoSaida])
def liquidadas():
    return listar_liquidadas()


@router.get("/vencidas", response_model=list[TransacaoSaida])
def vencidas(data_referencia: date | None = None):
    return listar_vencidas(data_referencia)


@router.post("/recorrencias", response_model=list[TransacaoSaida], status_code=201)
def recorrencias(dados: RecorrenciaEntrada):
    return gerar_recorrencias(**dados.model_dump())


@router.get("/{id_transacao}", response_model=TransacaoSaida)
def buscar(id_transacao: int):
    transacao = buscar_transacao_por_id(id_transacao)
    if transacao is None:
        raise HTTPException(status_code=404, detail="Transação não encontrada")
    return transacao


@router.put("/{id_transacao}", response_model=TransacaoSaida)
def atualizar(id_transacao: int, dados: TransacaoEntrada):
    transacao = buscar_transacao_por_id(id_transacao)
    if transacao is None:
        raise HTTPException(status_code=404, detail="Transação não encontrada")
    for campo, valor in dados.model_dump().items():
        setattr(transacao, campo, valor)
    return atualizar_transacao(transacao)


@router.delete("/{id_transacao}", status_code=204)
def remover(id_transacao: int):
    if not remover_transacao(id_transacao):
        raise HTTPException(status_code=404, detail="Transação não encontrada")


@router.post("/{id_transacao}/liquidar", response_model=TransacaoSaida)
def liquidar(id_transacao: int, data_liquidacao: date | None = None):
    try:
        return liquidar_transacao(id_transacao, data_liquidacao)
    except ValueError as erro:
        raise erro_http(erro)