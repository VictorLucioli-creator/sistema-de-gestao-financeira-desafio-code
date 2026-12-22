from fastapi import FastAPI

from app.api.relatorio_routes import router as relatorio_router
from app.api.transacao_routes import router as transacao_router
from app.database import Base, engine

Base.metadata.create_all(engine)

app = FastAPI(title="FinCore - Gestão Financeira")
app.include_router(transacao_router)
app.include_router(relatorio_router)