# Registro de Uso de Inteligência Artificial

Este documento registra de que forma a inteligência artificial (IA) foi utilizada durante o Desafio DEV1 (sistema de gestão financeira).

## Princípio adotado

De acordo com a política do desafio, a IA pode ser utilizada para esclarecer conceitos, consultar exemplos e apoiar a configuração do ambiente. Neste projeto, a IA também escreveu a estrutura e parte do código de várias funções, a meu pedido e por falta de tempo. Eu tomei as decisões das regras de negócio, preenchi partes da lógica, executei e testei cada etapa, e estou estudando cada conceito para conseguir explicá-lo. Cada uso está descrito abaixo.

## 1. Ferramentas iniciais

1. Utilizei a IA, em uma conversa anterior, para apoio na instalação e configuração do Git, do GitHub e do GitHub Desktop.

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

24. Stack escolhida: Python com FastAPI e banco de dados SQLite.

## 7. Desenvolvimento do código (19/12/2026 a 22/12/2026)

25. Pedi à IA que explicasse o que é um Enum e como funciona uma classe em Python. Ela explicou com exemplos de outros assuntos (semáforo e empréstimo de livro).

26. Para o Enum de status, a IA me passou o código pronto. Para o Enum de tipo, ela me deu um molde com lacunas, e eu escrevi e corrigi sozinho. Testei os dois no terminal e fiz o commit.

27. Pedi à IA que explicasse o que é um commit e para que serve cada comando (add, commit, push).

28. Executei um teste comparando 0.1 + 0.2 com float e com Decimal. A IA explicou por que o float tem erro de precisão e por que o projeto usará Decimal para valores monetários.

29. Banco de dados: a IA explicou o que é um ORM (SQLAlchemy) e escreveu o `database.py` e as colunas do modelo `Transacao`. Eu criei os arquivos, executei e corrigi erros de colagem (arquivo de enums sobrescrito e indentação), usando `git restore`.

30. Camada de persistência: a IA explicou o padrão repository e escreveu as funções de acesso ao banco (adicionar, buscar, listar, atualizar, remover e filtrar por status). Eu colei, testei no terminal e commitei.

31. Liquidação: a IA explicou o conceito de idempotência (não liquidar duas vezes) e montou a estrutura da função. Eu escolhi os valores da regra (status PENDENTE para LIQUIDADO e a mensagem de erro), e a IA montou o código final com as minhas escolhas.

32. Contas vencidas: a IA explicou a regra (pendente com vencimento anterior à data de referência) e montou a estrutura. Eu preenchi as partes da regra (PENDENTE e o operador `<`).

33. Recorrência mensal: a IA explicou o `calendar.monthrange`, propôs a regra do último dia do mês para meses curtos (que adotei) e escreveu a função `data_no_mes` e a estrutura de `gerar_recorrencias`. Eu preenchi a condição que evita duplicidade (`not`) e testei com os meses de janeiro a março.

34. Fluxo de caixa e totais por categoria: a IA explicou a diferença entre data de vencimento e data de liquidação, e escreveu a estrutura das funções. Eu preenchi o sinal negativo das despesas e o tipo RECEITA, e testei no terminal.

35. Por falta de tempo, em várias partes pedi à IA o código completo, e ela montou os arquivos finais a partir das minhas escolhas. Estou estudando cada conceito para explicá-lo.

36. A IA escreveu os arquivos da API (schemas, rotas de transações, rotas de relatórios e `main.py`) a meu pedido e explicou o papel de cada camada. Eu criei os arquivos, executei a API, testei no Swagger (inclusive o erro 422 para valor negativo) e corrigi os problemas de colagem.

37. A IA escreveu os testes automatizados (`conftest.py`, regras de negócio e API) e explicou o que é uma fixture e o que cada teste verifica. Eu criei os arquivos, executei o `pytest` e commitei.

38. A IA escreveu o texto do README, e eu revisei e publiquei. Ela explicou a função do README (documentação e reprodutibilidade).

39. A IA orientou o uso do Git (`git add` com caminhos específicos para não incluir a pasta `estudos/`, commits semânticos e push) e a geração do `requirements.txt` com `pip freeze`. Eu executei os comandos.

40. A IA explicou a validação em duas camadas (Pydantic na API, com `gt=0`, e `ValueError` no modelo `Transacao`) e a diferença entre os códigos HTTP 400, 404 e 422, para eu conseguir explicar essas decisões.

41. Todo o uso de IA do desafio está registrado neste arquivo e será descrito também na seção de dificuldades do relatório técnico.