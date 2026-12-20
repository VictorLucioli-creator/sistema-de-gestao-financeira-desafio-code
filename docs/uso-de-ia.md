# Registro de Uso de Inteligência Artificial

Este documento registra de que forma a inteligência artificial (IA) foi utilizada durante o Desafio DEV1 (sistema de gestão financeira).

## Princípio adotado

De acordo com a política do desafio, a IA pode ser utilizada para esclarecer conceitos, consultar exemplos e apoiar a configuração do ambiente. A lógica de negócio do núcleo do sistema (transações, liquidação, recorrência e fluxo de caixa) será escrita e compreendida por mim.

## 1. Ferramentas iniciais

1. Utilizei a IA, em uma conversa anterior, para apoio na instalação e configuração do Git, do GitHub e do GitHub Desktop. (Descrever aqui, com minhas palavras, o que foi perguntado e feito.)

## 2. Leitura do desafio

2. Enviei o PDF do desafio para a IA e conferi as regras de entrega, a stack permitida e a política de uso de IA.

3. Confirmei que o uso de bibliotecas é permitido, desde que eu compreenda o que meu código faz com elas.

## 3. Configuração do ambiente Python (09/12/2026 a 11/12/2026)

4. Ao criar o ambiente virtual (venv), ocorreu uma falha no `ensurepip`. Pedi ajuda à IA para entender o erro.

5. A IA indicou que o problema estava na instalação do Python, e não no meu projeto.

6. Tentei reparar a instalação, mas o instalador informou que um arquivo estava em uso. Decidi então desinstalar o Python.

7. Apaguei a pasta do Python antigo e instalei novamente a partir do site oficial (python.org).

8. O comando `python` não foi reconhecido pelo Windows (problema de PATH). Utilizei `py -m venv .venv` para contornar.

9. Compreendi que a venv é um ambiente isolado, que mantém as bibliotecas do projeto separadas das do computador, e que a pasta `.venv` não deve ser enviada ao GitHub.

10. Aprendi que, no PowerShell, o ambiente é ativado com `.\.venv\Scripts\Activate.ps1`.

## 4. Bibliotecas

11. Pedi sugestões de bibliotecas e a IA indicou FastAPI, Uvicorn, SQLAlchemy e Pytest.

12. Executei `pip install fastapi uvicorn sqlalchemy pytest` com a venv ativa.

13. A IA sugeriu também o httpx (para testar a API) e o Ruff (para verificar o estilo do código).

14. Gerei o arquivo `requirements.txt` com `pip freeze > requirements.txt` e conferi o conteúdo.

15. Compreendi a função de cada biblioteca: FastAPI cria a API; Uvicorn executa o servidor; SQLAlchemy acessa o banco de dados; Pytest executa os testes; httpx simula requisições nos testes; Ruff verifica o estilo do código.

16. A IA explicou que valores monetários não devem usar `float`, por causa de erros de precisão, e que o correto é usar `Decimal` ou centavos inteiros.

## 5. Controle de versão com Git (17/12/2026 e 18/12/2026)

17. A IA orientou conferir o `.gitignore` (`.venv/` e `__pycache__/`) e usar `git status` antes de cada commit. Conferi que a pasta `.venv` não aparecia na lista.

18. Pedi uma forma de organizar os arquivos pelo terminal. A IA indicou os comandos `New-Item` (criar a pasta `docs`), `Copy-Item` (copiar este registro para `docs`) e `Move-Item` (retirar um PDF temporário da pasta do projeto), que eu executei.

19. Realizei o commit com `git add .` e `git commit -m`, usando prefixo semântico (`chore:`), conforme o desafio solicita.

20. Pelo resultado do commit, percebi que um arquivo de teste com espaços no nome havia sido incluído. Removi com `git rm` e fiz um novo commit, mantendo o histórico organizado.

21. Compreendi a função de cada comando: `git add` seleciona as mudanças; `git commit` as grava no histórico; `git rm` remove um arquivo; `git push` envia os commits ao GitHub.

22. Verifiquei no GitHub que a branch `feature/code-challenge` ainda continha apenas o commit inicial e que os meus commits estavam somente no computador.

23. Executei `git push`, autorizei o acesso à minha conta do GitHub pelo navegador (Git Credential Manager) e confirmei no GitHub que as pastas `app`, `docs` e `tests` e o arquivo `requirements.txt` apareceram na branch.

## 6. Decisões minhas

24. Stack escolhida: Python com FastAPI e banco de dados SQLite. (Confirmar antes de entregar.)
## 7. Primeiros códigos (19/12/2026 e 20/12/2026)

25. Pedi à IA que explicasse o que é um Enum e como funciona uma classe em Python. Ela explicou com exemplos de outros assuntos (semáforo e empréstimo de livro).
26. Para o Enum de status, a IA me passou o código pronto. Para o Enum de tipo, ela me deu um molde com lacunas, e eu escrevi e corrigi sozinho. Testei os dois no terminal e fiz o commit.
27. Pedi à IA que explicasse o que é um commit e para que serve cada comando (add, commit, push).
28. Executei um teste comparando 0.1 + 0.2 com float e com Decimal. A IA explicou por que o float tem erro de precisão e por que o projeto usará Decimal para valores monetários.
