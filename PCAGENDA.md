# 📊 Tabela: PCAGENDA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAGENDA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODOPERADORA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CONTATO | VARCHAR2(40) | Indica o nome do contato. | OPERACIONAL | — |
| RESPOSTA | VARCHAR2(500) | Sem descrição | OPERACIONAL | — |
| DIASEMANA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| HORA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCAB | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTAB | DATE | Sem descrição | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Indica a data de fechamento da agenda. | OPERACIONAL | — |
| CODPESQUISA | NUMBER(8,0) | Indica o código da pesquisa. | OPERACIONAL | — |
| TIPO | VARCHAR2(2) | Indica o tipo Agenda. | OPERACIONAL | — |
| CODMOTIVO | NUMBER(8,0) | Código Motivo Agenda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
