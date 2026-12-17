# 📊 Tabela: PCLOTELOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial do Lote | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto do lote | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| DATA | DATE | Data e hora da movimentação | OPERACIONAL | — |
| QT_ANT | NUMBER(22,8) | Estoque anterior | OPERACIONAL | — |
| QT | NUMBER(22,8) | Estoque atual | OPERACIONAL | — |
| QTEST_ANT | NUMBER(22,8) | Estoque contábil anterior | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Estoque contábil atual | OPERACIONAL | — |
| QTRESERV_ANT | NUMBER(22,8) | Estoque reservado anterior | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Estoque reservado atual | OPERACIONAL | — |
| QTBLOQUEADA_ANT | NUMBER(21,8) | Estoque bloqueado anterior | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(21,8) | Estoque bloqueado atual | OPERACIONAL | — |
| QTINDENIZ_ANT | NUMBER(21,8) | Estoque avariado anterior | OPERACIONAL | — |
| QTINDENIZ | NUMBER(21,8) | Estoque avariado atual | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(80) | Rotina ou processo que realizou a movimentação | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Usuário responsável e executor pela movimentação | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Estação originadora da movimentação | OPERACIONAL | — |
| IDENTIFICADOR | NUMBER(16,0) | NUMERO DO PEDIDO/ MOVIMENTACAO QUE MOVIMENTOU O LOTE | OPERACIONAL | — |
| QTINDUSTRIA | NUMBER(20,6) | Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| QTINDUSTRIAANT | NUMBER(20,6) | Campo destinado a quantidade de produtos que anteriormente estava em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| OBSAPLICACAO | VARCHAR2(200) | Observação da aplicação | OPERACIONAL | — |
| OBSAPLICACAO_ANT | VARCHAR2(200) | Observação da aplicação anterior | OPERACIONAL | — |
| DATAFABRICACAO_ANT | DATE | Data de Fabricação anterior do lote | OPERACIONAL | — |
| DATAFABRICACAO | DATE | Data de Fabricação atual do lote | OPERACIONAL | — |
| DTVALIDADE_ANT | DATE | Data de Validade anterior do lote | OPERACIONAL | — |
| DTVALIDADE | DATE | Data de Validade atual do lote | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
