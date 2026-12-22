# 📊 Tabela: PCLOGUSUARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGOLOG | NUMBER | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOMEUSUARIO | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| DATAHORALOGON | DATE | Sem descrição | OPERACIONAL | — |
| DATAHORALOGOFF | DATE | Sem descrição | OPERACIONAL | — |
| NOMEMAQUINA | VARCHAR2(255) | Sem descrição | OPERACIONAL | — |
| SUCESSOLOGON | CHAR(1) | Sem descrição | OPERACIONAL | — |
| MOTIVOINSUCESSOLOGON | VARCHAR2(255) | Sem descrição | OPERACIONAL | — |
| IPORIGEM | VARCHAR2(60) | IP de origem da requisição de logon | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
