# Automação de Cobrança de Notas Fiscais

Desenvolvi uma automação corporativa para acompanhar notas fiscais com postagem pendente e encaminhar cobranças aos responsáveis. A solução reúne dados de fontes distintas, aplica critérios de triagem e registra o processamento de cada ciclo.

## Objetivo

Reduzir a triagem manual e facilitar a regularização de notas fiscais. Cada responsável recebe uma lista consolidada de pendências, enquanto a operação acompanha exceções e verifica o que já foi processado.

## Principais funcionalidades

- Extrair pendências do Power BI e consultar informações complementares no SGI quando necessário.
- Validar e tratar os dados, identificar notas elegíveis para cobrança e impedir o encaminhamento quando faltam informações essenciais.
- Agrupar notas por responsável e preparar notificações HTML com planilhas de apoio.
- Enviar notificações pelo Outlook no ambiente corporativo e registrar o processamento por ciclo para apoiar auditoria, deduplicação e acompanhamento das execuções.

## Fluxo de funcionamento

O diagrama representa a automação corporativa. A consulta complementar é usada nos casos em que a identificação ou o encaminhamento requer informações adicionais.

```mermaid
flowchart TD
    A[Extração automatizada no Power BI] --> B[Validação e identificação de pendências]
    B --> C[Consulta complementar ao SGI quando aplicável]
    C --> D[Agrupamento por responsável]
    D --> E[Preparação e envio das notificações]
    E --> F[Registro por ciclo e acompanhamento]
```

## Exemplo de notificação

A prévia usa dados e identidade visual fictícios. Ela identifica o fornecedor e o funcionário responsável e mostra a data de criação da postagem.

Prévia de cobrança com o grupo Postado, a amostra de 20 documentos e a indicação do total da carteira fictícia.

![Notificação fictícia com total de pendências e amostra de 20 documentos](docs/notificacao.png)

## Resultados alcançados

Com o apoio da automação e a atuação das áreas responsáveis, a operação registrou:

- **69% de redução nas pendências de notas fiscais.**
- **96% de redução nas notas fiscais em situações de exceção.**

Os percentuais correspondem ao trabalho no ambiente corporativo.

## Tecnologias utilizadas

| Tecnologia | Aplicação no projeto corporativo |
| --- | --- |
| Python | Orquestração do fluxo, validação e agrupamento dos registros. |
| Power BI | Fonte de dados para identificar pendências por meio de consultas DAX. |
| API REST do Power BI | Consulta automatizada dos dados do modelo, com autenticação gerenciada via MSAL. |
| Selenium e Chrome | Consulta complementar ao SGI nos casos aplicáveis. |
| SQLite | Registro de auditoria e controle de processamento por ciclo. |
| Outlook | Preparação e envio das notificações corporativas. |
| HTML | Composição do conteúdo das notificações. |
| XLSX | Planilha de apoio com os registros agrupados. |

## Implementação demonstrativa

A amostra independente ilustra validação, seleção por prazo, agrupamento por responsável e tratamento de duplicatas e conflitos. Usa somente a biblioteca padrão do Python, CSV fictício e HTML local. A data de referência é configurável. A saída é criada em um diretório novo, sem conexão com sistemas externos ou envio de e-mails.

Com Python 3.10 ou superior, a partir da raiz do repositório:

```sh
python cobranca_nf_demo.py exemplos/pendencias.csv saida --referencia 2026-12-16
python -m unittest discover -s tests -v
```

A amostra gera duas notificações e aponta três linhas com exceções. Veja o [HTML de exemplo](exemplos/notificacao.html).

Os comandos anteriores executam ou testam a amostra simplificada. A evidência visual completa usa dados sintéticos próprios. Para regenerar o HTML da imagem, execute na raiz do repositório:

```sh
python evidencia_email.py
```
