# 📊 Tabela: PCHISTESTLOTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTEST | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTRESERV | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTBLOQUEADA | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| QTINDENIZ | NUMBER(22,8) | Sem descrição | OPERACIONAL | — |
| DTGERACAO | DATE | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTINDUSTRIA | NUMBER(20,6) | Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação. | OPERACIONAL | — |
| QTCROSSDOCK | NUMBER(22,8) | Saldo Estoque em Crossdocking | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
