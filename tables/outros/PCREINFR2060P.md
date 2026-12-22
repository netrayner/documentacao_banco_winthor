# 📊 Tabela: PCREINFR2060P

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDPROCESSO | NUMBER(8,0) | Código do processo | OPERACIONAL | — |
| R2060I_ID | NUMBER(8,0) | Chave estrangeira com a tabela PCREINFR2060I | OPERACIONAL | — |
| TIPPROCESSO | NUMBER(8,0) | Tipo do processo | OPERACIONAL | — |
| NUMPROCESSO | VARCHAR2(21) | Número do processo | OPERACIONAL | — |
| VLRPROCESSO | NUMBER(12,2) | Valor do processo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
