# 📊 Tabela: PCREINFR2055P

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(22,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| IDPROCESSO | NUMBER(8,0) | Código do processo | OPERACIONAL | — |
| R2055I_ID | NUMBER(8,0) | Chave estrangeira com a tabela PCREINFR2055I | CHAVE ESTRANGEIRA (FK) | [PCREINFR2055I](PCREINFR2055I.md) |
| TIPOPROCESSO | NUMBER(8,0) | Tipo do processo | OPERACIONAL | — |
| NUMPROCESSO | VARCHAR2(21) | Número do processo | OPERACIONAL | — |
| VLRPROCESSO | NUMBER(12,2) | Valor do processo | OPERACIONAL | — |
| VLRCONTRIBPREV | NUMBER(12,2) | Valor da contribuição previdencial | OPERACIONAL | — |
| VLRGILRAT | NUMBER(12,2) | Valor do GILRAT | OPERACIONAL | — |
| VLRSENAR | NUMBER(12,2) | Valor do SENAR | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
