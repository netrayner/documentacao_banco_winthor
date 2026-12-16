# 📊 Tabela: PCATRIBINVENTRF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMINVENT | NUMBER(8,0) | Número do inventário | OPERACIONAL | — |
| MATCONT | NUMBER(8,0) | Matrícula do contador | OPERACIONAL | — |
| CONTAGEM | VARCHAR2(20) | Número da contagem | OPERACIONAL | — |
| CODLOCAL | VARCHAR2(20) | Código do local | OPERACIONAL | — |
| DTINICONT | DATE | Data de início da contagem | OPERACIONAL | — |
| DTFIMCONT | DATE | Data final da contagem | OPERACIONAL | — |
| ATUALIZADO | VARCHAR2(1) | Se o inventario foi ou não atualizado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
