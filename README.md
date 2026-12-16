# Automação de Cobrança de Notas Fiscais

Notas fiscais com postagem pendente exigem acompanhamento de prazos e responsáveis. Quando a triagem é manual, fica mais difícil distinguir o que deve ser cobrado, o que já foi regularizado e o que precisa de revisão.

Desenvolvi uma automação para consolidar pendências, aplicar critérios de cobrança, agrupar registros por responsável e preparar notificações. O controle por ciclo ajuda a evitar cobranças duplicadas e dá à operação uma trilha para investigar exceções.

## Resultados no ambiente corporativo

O trabalho conjunto das automações desenvolvidas e das áreas responsáveis contribuiu para:

- **69% de redução nas pendências de notas fiscais.**
- **96% de redução nas notas fiscais em situações de exceção.**

Os percentuais são resultados corporativos. A amostra abaixo ilustra o fluxo com dados fictícios.

## Como funciona a demonstração

```mermaid
flowchart LR
    A[CSV fictício] --> B[Validar campos e datas]
    B --> C[Consolidar por nota]
    C --> D[Selecionar notas abertas e vencidas]
    D --> E[Agrupar por responsável]
    E --> F[Gerar HTML local]
    B --> G[Registrar exceções no terminal]
    C --> G
```

A amostra consolida linhas idênticas e retira do fluxo notas com informações conflitantes. Uma nota aberta entra na cobrança quando seu vencimento é anterior à data de referência. Cada responsável recebe uma prévia HTML local com suas pendências. As exceções são listadas no terminal por linha de origem.

![Prévia de notificação fictícia com duas notas fiscais em atraso](docs/notificacao.png)

## Tecnologias e execução

No projeto corporativo, Python organizou o fluxo, com Power BI como fonte, SGI como apoio à consulta, Outlook para notificações e SQLite para auditoria. A demonstração usa apenas a biblioteca padrão do Python, CSV e HTML. Funciona offline e gera arquivos em uma pasta nova a cada execução.

Com Python 3.10 ou superior, a partir da raiz do repositório:

```sh
python cobranca_nf_demo.py exemplos/pendencias.csv saida --referencia 2026-12-16
python -m unittest discover -s tests -v
```

A amostra gera duas notificações e aponta três linhas com exceções. O [HTML de exemplo](exemplos/notificacao.html) pode ser aberto localmente.
