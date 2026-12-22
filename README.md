# FinCore - Sistema de Gestão Financeira

Sistema de gestão financeira desenvolvido para o desafio DEV1 do processo seletivo da CODE Jr. 2027.1.
Permite cadastrar receitas e despesas, controlar contas a pagar e a receber, gerar transações
recorrentes mensais e consultar o fluxo de caixa por período e por categoria.

## Tecnologias

- Python, FastAPI e Uvicorn
- SQLite com SQLAlchemy
- Pydantic (validação)
- Pytest (testes)

## Arquitetura

O projeto é dividido em camadas:

| Camada | Pasta | Responsabilidade |
| --- | --- | --- |
| Interface | `app/api`, `app/schemas` | Rotas HTTP e validação dos dados de entrada e saída |
| Regras de negócio | `app/services` | Liquidação, contas vencidas, recorrência e fluxo de caixa |
| Persistência | `app/repositories`, `app/database.py` | Acesso ao banco SQLite |
| Modelos | `app/models` | Tabela `transacoes` e Enums de tipo e status |

## Como executar

```bash
git clone https://github.com/VictorLucioli-creator/sistema-de-gestao-financeira-desafio-code.git
cd sistema-de-gestao-financeira-desafio-code
git checkout feature/code-challenge
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A documentação interativa (Swagger) fica em http://127.0.0.1:8000/docs.
O banco `fincore.db` é criado automaticamente na primeira execução.

## Testes

```bash
pytest
```

Os testes usam um banco SQLite temporário e não alteram o `fincore.db`.

## Principais endpoints

| Método | Rota | Função |
| --- | --- | --- |
| POST | `/transacoes` | Cria uma transação |
| GET | `/transacoes` | Lista todas |
| GET | `/transacoes/{id}` | Busca por id |
| PUT | `/transacoes/{id}` | Atualiza |
| DELETE | `/transacoes/{id}` | Remove |
| POST | `/transacoes/{id}/liquidar` | Liquida uma transação pendente |
| GET | `/transacoes/pendentes` | Lista pendentes |
| GET | `/transacoes/liquidadas` | Lista liquidadas |
| GET | `/transacoes/vencidas` | Lista vencidas (parâmetro opcional `data_referencia`) |
| POST | `/transacoes/recorrencias` | Gera transações mensais de um período |
| GET | `/relatorios/fluxo-de-caixa` | Fluxo de caixa de um período |
| GET | `/relatorios/categorias` | Totais por categoria de um período |

## Regras de negócio

- **Valor:** deve ser positivo e é tratado como `Decimal`, nunca como `float`.
- **Status:** `pendente`, `liquidado` ou `cancelado`. Toda transação nasce pendente.
- **Liquidação:** só é possível liquidar uma transação pendente. Tentar liquidar de novo gera erro,
  então não há liquidação duplicada. A data de liquidação é registrada.
- **Vencida:** transação pendente com data de vencimento anterior à data de referência (hoje, por padrão).
- **Recorrência mensal:** para cada mês do período, cria a transação se ela ainda não existir
  (mesma descrição, categoria, tipo e data), então rodar duas vezes não duplica.
  Quando o dia de vencimento não existe no mês (por exemplo, dia 31 em fevereiro),
  usa-se o último dia do mês.
- **Fluxo de caixa:** o realizado soma as transações liquidadas pela **data de liquidação**; o previsto
  soma as pendentes pela **data de vencimento**.
  Saldo realizado = receitas liquidadas - despesas liquidadas.
  Saldo projetado = saldo realizado + receitas pendentes - despesas pendentes.

## Uso de IA

O uso de IA durante o desafio está registrado em [`docs/uso-de-ia.md`](docs/uso-de-ia.md).