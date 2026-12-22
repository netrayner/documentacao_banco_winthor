# 📊 Tabela: PCINVENTENDERECO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| DTATUALIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| VERSAO | NVARCHAR2(28) | VERSAO DA ROTINA | OPERACIONAL | — |
| INVENTOS | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VALIDAESTOQUE | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DIGITACEGA | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| TODOSENDERECOS | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| RF | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| ATUALIZADO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODPARAM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Indica a matricula do funcionário que cancelou o inventário | OPERACIONAL | — |
| DTCANCEL | DATE | Indica a data que o inventário foi cancelado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
