from datetime import date

from fastapi import APIRouter, HTTPException

from app.services.fluxo_caixa_service import fluxo_de_caixa, totais_por_categoria

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


def validar_periodo(inicio, fim):
    if inicio > fim:
        raise HTTPException(
            status_code=400, detail="A data inicial não pode ser maior que a final"
        )


@router.get("/fluxo-de-caixa")
def fluxo(inicio: date, fim: date):
    validar_periodo(inicio, fim)
    resultado = fluxo_de_caixa(inicio, fim)
    return {chave: str(valor) for chave, valor in resultado.items()}


@router.get("/categorias")
def categorias(inicio: date, fim: date):
    validar_periodo(inicio, fim)
    resultado = totais_por_categoria(inicio, fim)
    return {categoria: str(total) for categoria, total in resultado.items()}