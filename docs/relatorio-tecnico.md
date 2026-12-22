# Relatório Técnico: FinCore (Desafio DEV1, CODE Jr. 2027.1)

**Candidato:** Victor Lucioli

## 1. Contextualização

Este relatório descreve o sistema de gestão financeira que desenvolvi para o Desafio DEV1 do processo seletivo 2027.1 da CODE Jr., empresa júnior da faculdade Dom Helder.

No desafio, a FinCore é uma empresa fictícia em crescimento que controla receitas, despesas e compromissos em planilhas espalhadas. Por isso, a diretoria não tem uma visão confiável do dinheiro disponível, das contas vencidas e das contas que ainda vão vencer.

Para resolver esse problema, criei o núcleo de um sistema que reúne essas informações em um só lugar. Ele é uma API em Python que registra as transações financeiras, controla as contas a pagar e a receber, gera transações recorrentes todos os meses e calcula o fluxo de caixa por período e por categoria.

Sou estudante do 1º período de Ciência da Computação, e este foi o meu primeiro projeto com API e banco de dados.

## 2. Interpretação do desafio

O desafio pedia um sistema de gestão financeira com quatro funcionalidades principais, usando Python, banco de dados relacional e separação em camadas. Interpretei cada uma da seguinte forma:

1. **Cadastro de transações:** cada transação tem descrição, categoria, tipo (receita ou despesa), valor positivo, data de vencimento e status (pendente, liquidado ou cancelado). Toda transação nova começa como pendente, e uma transação liquidada precisa ter a data de liquidação.

2. **Contas a pagar e a receber:** o sistema lista as transações pendentes, liquidadas e vencidas, e permite liquidar uma transação sem que ela seja liquidada duas vezes.

3. **Transações recorrentes:** o sistema gera uma transação por mês, dentro de um período informado, sem duplicar as que já existem quando o processo é executado de novo.

4. **Fluxo de caixa e relatórios:** o sistema calcula o saldo realizado, o valor pendente e a projeção de um período, também separado por categoria.

Como o enunciado deixou alguns pontos em aberto, adotei estas premissas:

- **Conta vencida:** é a transação pendente com data de vencimento anterior à data de referência. Se nenhuma data for informada, usa-se a data de hoje.
- **Meses curtos na recorrência:** quando o dia de vencimento não existe no mês (por exemplo, dia 31 em fevereiro), a transação é criada no último dia daquele mês.
- **Data de vencimento e data de liquidação:** são tratadas de forma separada. O saldo realizado considera as transações liquidadas pela data de liquidação, e os valores pendentes consideram a data de vencimento.
- **Valores em dinheiro:** são calculados com `Decimal`, e não com `float`, para evitar erros de arredondamento.

## 3. Arquitetura

Organizei o sistema em partes, e cada parte tem uma função só. Assim, o código fica mais fácil de entender, de testar e de mudar. Essa forma de organizar se chama arquitetura em camadas.

- **Entrada e saída (interface):** fica em `app/api` e `app/schemas`. Recebe os pedidos, confere se os dados estão corretos e devolve a resposta ou a mensagem de erro.
- **Regras do sistema (regras de negócio):** fica em `app/services`. Guarda as regras: pagar uma conta, descobrir as contas atrasadas, repetir contas todo mês e calcular o fluxo de caixa.
- **Guardar os dados (persistência):** fica em `app/repositories` e `app/database.py`. Salva e busca as informações no banco de dados.
- **Modelos:** fica em `app/models`. Define como é uma transação e quais são os tipos e os status permitidos.

Um pedido passa pelas partes nesta ordem: primeiro a entrada, depois as regras, e por último o banco de dados.

Por exemplo, para dar baixa em uma conta, a entrada recebe o pedido, as regras conferem se a conta ainda está pendente e anotam a data do pagamento, e o banco de dados guarda a mudança. Para cadastrar, consultar, alterar ou apagar uma transação, que não têm regras além de conferir os dados, a entrada fala direto com a parte que guarda os dados.

Separar assim traz três vantagens: as regras ficam todas em um só lugar, é possível trocar o banco de dados sem mexer nas regras, e cada parte pode ser testada sozinha. Os testes ficam na pasta `tests`, e a documentação, na pasta `docs`.

## 4. Decisões técnicas

Estas foram as principais escolhas do projeto e o motivo de cada uma:

- **FastAPI:** é uma ferramenta para criar APIs em Python. Escolhi porque confere os dados automaticamente e gera sozinha uma página de testes (Swagger), o que ajudou a testar cada parte.

- **SQLite com SQLAlchemy:** o SQLite guarda os dados em um único arquivo, sem precisar instalar um servidor, o que é simples para um projeto deste tamanho. O SQLAlchemy permite usar o banco de dados escrevendo código Python.

- **Decimal para dinheiro:** o tipo `float` comete pequenos erros de arredondamento (por exemplo, `0.1 + 0.2` não dá exatamente `0.3`). Com dinheiro isso não pode acontecer, por isso usei `Decimal`. Na resposta da API, os valores saem como texto, para não perder a precisão.

- **Conferir os dados em duas partes:** a API recusa valores inválidos logo na entrada (por exemplo, valor negativo). E o próprio modelo da transação também recusa valor menor ou igual a zero e descrição vazia. Assim, a regra continua valendo mesmo que o código seja usado sem passar pela API.

- **Erros claros e padronizados:** quando algo dá errado, a API responde com um código e uma mensagem: 422 para dados inválidos, 404 quando a transação não existe e 400 quando a regra não permite a ação (por exemplo, liquidar uma transação já liquidada).

- **Liquidar só transação pendente:** assim, uma transação não é paga duas vezes.

- **Último dia do mês na recorrência:** quando o dia de vencimento não existe no mês, como dia 31 em fevereiro, a transação é criada no último dia daquele mês. Escolhi essa regra porque mantém uma cobrança em todos os meses e é fácil de explicar.

- **Não repetir a mesma transação:** antes de criar uma transação recorrente, o sistema confere se já existe uma com a mesma descrição, categoria, tipo e data. Por isso, rodar a geração duas vezes não duplica nada.

- **Nomes dos arquivos:** o desafio pedia nomes em kebab-case, respeitando o padrão da linguagem. Nos arquivos de documentação usei hífen (por exemplo, `uso-de-ia.md`). Nos arquivos Python usei `snake_case` (por exemplo, `transacao_service.py`), porque o Python não permite hífen no nome de um arquivo que será importado.

- **Testes com banco temporário:** os testes usam um banco criado só para eles, então não mexem nos dados reais.

## 5. Dificuldades encontradas

Este foi o meu primeiro projeto com API e banco de dados, e tive dificuldades em várias etapas. Abaixo estão as principais, o que fiz para resolver e o que aprendi.

**1. Ferramentas iniciais.** No começo, tive dificuldade para entender e instalar o Git, o GitHub, o GitHub Desktop e o VS Code. Assisti a vários vídeos no YouTube e fui testando até conseguir. Aprendi que o Git guarda o histórico do código e que o GitHub é o lugar onde esse histórico fica salvo na internet.

**2. Ambiente do Python.** Ao criar o ambiente virtual (venv), apareceu um erro no `ensurepip`. Depois de tentar reparar a instalação sem sucesso, desinstalei o Python e instalei de novo pelo site oficial. Como o comando `python` não foi reconhecido pelo Windows, passei a usar `py -m venv .venv`. Aprendi que o ambiente virtual mantém as bibliotecas do projeto separadas das do computador.

**3. Erros de colagem e de indentação.** O Python depende dos espaços no começo das linhas. Em vários momentos, colei código no arquivo errado ou com espaços a mais, o que causou erros. Em um deles, o arquivo de status foi sobrescrito por engano. Resolvi com o comando `git restore`, que devolve o arquivo à última versão salva. Aprendi a conferir o nome da aba antes de colar e a usar o `git status` e o `git diff` para ver o que mudou.

**4. Arquivos errados no commit.** Em um commit, um arquivo de teste com espaços no nome foi enviado por engano. Removi com `git rm` e fiz um novo commit. Depois disso, passei a escolher os arquivos um a um no `git add`, para não enviar a pasta de estudos nem o banco de dados.

**5. Entender as regras do sistema.** As partes mais difíceis de entender foram a liquidação sem duplicar, a diferença entre data de vencimento e data de liquidação e a recorrência nos meses curtos. Para cada uma, estudei o conceito, testei no terminal com exemplos e depois criei testes automatizados.

**6. Pouco tempo e muito conteúdo.** Como estou no primeiro período, precisei aprender Python, banco de dados, API e Git ao mesmo tempo, em poucos dias.

**Uso de inteligência artificial.** Usei a IA para explicar conceitos, mostrar exemplos e tirar dúvidas. Por falta de tempo, a IA também escreveu a estrutura e parte do código de várias funções, os arquivos da API, os testes, o README e rascunhos das seções deste relatório. Eu criei os arquivos, executei, testei, corrigi os erros e conferi o resultado. Todo o uso de IA está registrado, item por item, no arquivo `docs/uso-de-ia.md`.

## 6. Melhorias futuras

Com mais tempo, eu faria estas melhorias:

- **Cancelar transações:** o status "cancelado" existe no sistema, mas ainda não há uma rota para cancelar uma transação, e os relatórios ignoram as canceladas. Eu criaria essa rota e definiria como ela entra nos relatórios.

- **Login e usuários:** hoje qualquer pessoa que acessa a API vê todas as transações. Com login, cada usuário veria apenas as suas.

- **Atualizar o banco de dados com segurança:** hoje as tabelas são criadas automaticamente. Para mudar a estrutura no futuro sem perder dados, eu usaria uma ferramenta de migrações, como o Alembic.

- **Banco de dados maior:** trocar o SQLite pelo PostgreSQL, que aguenta mais usuários ao mesmo tempo.

- **Outras repetições:** além da recorrência mensal, incluir repetição semanal, anual e parcelamentos.

- **Filtros e páginas nas listas:** buscar por categoria e por período, e dividir as listas longas em páginas.

- **Exportar relatórios:** gerar o fluxo de caixa em CSV ou PDF.

- **Tela de uso (interface gráfica):** uma página web com gráficos, para quem não quer usar a API diretamente.

- **Docker e testes automáticos no GitHub:** empacotar o sistema com Docker, para rodar igual em qualquer computador, e executar os testes automaticamente a cada envio de código (integração contínua).

## 7. Conclusão

O FinCore foi concluído com as quatro funcionalidades pedidas no desafio: cadastro de transações, controle de contas a pagar e a receber, geração de transações recorrentes e fluxo de caixa por período e por categoria. O sistema foi organizado em camadas, usa `Decimal` para os valores em dinheiro, confere os dados de entrada e responde aos erros com mensagens claras. Os testes automatizados e a documentação interativa (Swagger) mostram que as regras funcionam como esperado.

Como estou no primeiro período, este projeto me fez aprender na prática Python, banco de dados, criação de API, testes e Git. Aprendi que organizar o código em camadas facilita encontrar e corrigir erros, e que escrever testes dá mais segurança para mudar o código.

Entendo que o sistema ainda tem limitações, como a falta de login e de uma rota para cancelar transações, descritas na seção de melhorias futuras. Mesmo assim, considero que o objetivo do desafio foi cumprido, e que o resultado me deixa preparado para aprender mais dentro da CODE Jr.

Agradeço a oportunidade de participar do processo seletivo.