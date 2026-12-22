# 📊 Tabela: PCLOGAPIOPERLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DTLOG | DATE | Data do log | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(100) | Identificador | OPERACIONAL | — |
| PROCESSO | VARCHAR2(100) | Nome do processo | OPERACIONAL | — |
| SUBPROCESSO | VARCHAR2(100) | Nome do sub-processo | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(4000) | Descrição da mensagem | OPERACIONAL | — |
| STACKTRACE | CLOB | Stack trace | OPERACIONAL | — |
| SEQUENCIAL | NUMBER(9,0) | Sequencial do log | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
