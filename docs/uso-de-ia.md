# Registro de uso de IA

Uso de IA permitido pela política do DEV1: esclarecer conceitos, consultar exemplos e orientar o ambiente.
A lógica de negócio do núcleo (transações, liquidação, recorrência, fluxo de caixa) será escrita e compreendida por mim.

## Instalação das ferramentas (conversa anterior)
1. Usei IA para me ajudar a instalar Git, GitHub e GitHub Desktop.
   (ajustar com o que realmente foi perguntado e feito)

## Leitura do desafio
2. Enviei o PDF do desafio e conferi com a IA as regras de entrega, a stack permitida e a política de IA.
3. Confirmei que posso usar bibliotecas, desde que eu entenda o que o meu código faz com elas.

## Ambiente Python (2026-12-09 a 2026-12-11)
4. Pedi ajuda para entender o erro na criação da venv (falha no `ensurepip`).
5. A IA indicou que o problema estava na instalação do Python e não no projeto.
6. Tentei reparar o Python, mas o instalador acusou arquivo em uso. Decidi desinstalar e instalar de novo.
7. Apaguei a pasta do Python antigo e reinstalei pelo python.org.
8. O comando `python` não foi reconhecido (PATH). Contornei usando `py -m venv .venv`.
9. Aprendi o que é uma venv, por que ela é usada e que a pasta `.venv` não vai para o GitHub.
10. Aprendi que no PowerShell a ativação é `.\.venv\Scripts\Activate.ps1`.

## Bibliotecas
11. Pedi sugestões de bibliotecas e a IA indicou fastapi, uvicorn, sqlalchemy e pytest.
12. Executei `pip install fastapi uvicorn sqlalchemy pytest` com a venv ativa.
13. A IA sugeriu também httpx (para testar a API) e ruff (lint/formatação).
14. Gerei o `requirements.txt` com `pip freeze > requirements.txt` e conferi o conteúdo.
15. Entendi o papel de cada uma: FastAPI cria a API, Uvicorn roda o servidor, SQLAlchemy acessa o banco, Pytest roda os testes, httpx simula chamadas nos testes e Ruff verifica o estilo do código.

## Git
16. A IA orientou conferir o `.gitignore` (`.venv/`, `__pycache__/`), usar `git status` antes do commit e padronizar nomes de arquivo sem espaços.

## Decisões minhas
17. Stack: Python com FastAPI (confirmar) e banco SQLite (confirmar).

---

Como manter este registro: a cada nova ajuda da IA, adicionar um número com
o que perguntei, o que a IA respondeu e o que eu decidi fazer.
