# HighTech Churches

Sistema de gerenciamento simples para apoiar a organização de uma igreja. O programa funciona pelo terminal e foi desenvolvido em Python para a atividade da disciplina Coding.

## Objetivo

Organizar informações de membros, ministérios, visitantes e eventos da igreja em um único sistema, aplicando funções, módulos, validações e operações de cadastro, consulta, alteração e exclusão (CRUD).

## Funcionalidades

### Membros

- Cadastrar, consultar, alterar e excluir membros.
- Associar cada membro a um ou mais ministérios.
- Registrar uma função em texto livre para cada ministério, como líder, ajudante ou outra função.
- Marcar membros como ativos ou inativos e filtrar a consulta por situação.

### Visitantes e acompanhamento

- Cadastrar, consultar, alterar e excluir visitantes.
- Registrar data da visita, telefone opcional, observações e autorização de contato.
- Exibir contatos autorizados previstos para o dia seguinte à visita.
- Manter os contatos pendentes visíveis depois da data prevista, identificando-os como atrasados.
- Gerar uma sugestão de mensagem com os próximos eventos cadastrados.
- Marcar o acompanhamento como concluído.

As mensagens são apenas sugestões para copiar e enviar manualmente. O sistema não envia mensagens nem se conecta ao WhatsApp ou a outros serviços. Um visitante só aparece para contato quando há telefone e autorização registrados.

### Programação

- Cadastrar, consultar, alterar e excluir eventos.
- Registrar eventos únicos ou recorrentes.
- Frequências recorrentes disponíveis: diária, semanal, quinzenal, mensal ou outra frequência descrita pelo usuário.
- Consultar eventos futuros para incluí-los na sugestão de mensagem ao visitante.

O sistema mostra até cinco eventos nos próximos 90 dias. Para frequências personalizadas, o texto da recorrência é exibido, mas a próxima data precisa ser confirmada manualmente, pois a regra livre não é calculada automaticamente.

## Requisitos

- Python 3.7 ou superior.
- Não são necessárias bibliotecas externas.

## Como executar

1. Abra o terminal dentro desta pasta.
2. Execute:

   ```bash
   python main.py
   ```

   Se o comando `python` não funcionar no Windows, tente `py main.py`.

3. Use os números apresentados no menu e siga as instruções exibidas no terminal.

## Organização do código

| Arquivo | Responsabilidade |
| --- | --- |
| `main.py` | Inicia o sistema e apresenta os menus principais. |
| `membros.py` | Operações de cadastro, consulta, alteração e exclusão de membros. |
| `visitantes.py` | Operações de visitantes e acompanhamento manual dos contatos. |
| `programacao.py` | Operações de eventos e cálculo de ocorrências das frequências conhecidas. |
| `utils.py` | Funções auxiliares de entrada, validação, confirmação e seleção por ID. |

## Armazenamento

Os dados são mantidos em listas Python somente durante a execução. Ao fechar o programa, os dados cadastrados são perdidos. O sistema não usa arquivos de dados nem banco de dados.

## Uso de inteligência artificial

Os prompts abaixo são versões organizadas e adaptadas das solicitações feitas durante o desenvolvimento; não são transcrições literais do histórico. Eles registram as etapas em que a IA foi utilizada, com seus objetivos e resultados.

### 1. Definição da regra de negócio

**Prompt:**

> Estou desenvolvendo um projeto acadêmico em Python para administrar informações de uma igreja. Considerando que o sistema deve funcionar exclusivamente pelo terminal e armazenar os dados em listas durante a execução, proponha uma regra de negócio para membros associados a vários ministérios, visitantes, acompanhamento de visitantes e programação de eventos únicos ou recorrentes. Inclua validações e delimite um escopo viável para a atividade.

**Objetivo:** definir o problema atendido, as entidades, as regras de relacionamento e o escopo inicial antes de começar a implementação.

**Resultado:** a IA ajudou a estruturar as regras para membros e ministérios, visitantes com contato autorizado, eventos recorrentes e acompanhamento manual no dia seguinte à visita. A proposta foi revisada para refletir as decisões do grupo.

### 2. Criação do README

**Prompt:**

> Com base nos arquivos e funcionalidades do projeto HighTech Churches, crie um README.md em português com objetivo, funcionalidades, requisitos, instruções de execução, organização dos módulos, armazenamento dos dados e uma seção sobre uso de IA com três prompts, seus objetivos e resultados. Descreva também as limitações reais do sistema.

**Objetivo:** documentar o projeto para que colegas e professor entendam sua finalidade, organização e forma de execução.

**Resultado:** foi criado este README com instruções de execução, descrição dos módulos e explicação de que os dados ficam somente em memória, as mensagens são manuais e frequências personalizadas exigem confirmação da data.

### 3. Preparação da seção de uso de IA

**Prompt:**

> O enunciado pede pelo menos três prompts usados durante o desenvolvimento, com objetivo e resultado. Organize uma seção para o README com um prompt para a regra de negócio, um para a criação do README e um para explicar a própria etapa de uso de IA. Deixe claro quando os textos forem versões adaptadas, e não transcrições literais.

**Objetivo:** atender ao requisito acadêmico de documentar o uso de IA e explicar o propósito de cada interação.

**Resultado:** a seção apresenta os três prompts, explica por que cada um foi usado e resume o resultado. A própria IA foi usada para organizar e explicar a documentação de seu uso, de forma transparente sobre a adaptação dos textos.

## Observação acadêmica

A equipe deve revisar o código, executar o sistema e compreender as funcionalidades antes da apresentação. O uso de IA serviu como apoio; as decisões e a validação final do projeto cabem aos integrantes do grupo.
