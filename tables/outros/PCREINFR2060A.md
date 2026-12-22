# 📊 Tabela: PCREINFR2060A

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2060I_ID | NUMBER(8,0) | Identificador do R2060 item | CHAVE ESTRANGEIRA (FK) | [PCREINFR2060I](PCREINFR2060I.md) |
| TPAJUSTE | NUMBER(1,0) | Tipo de ajuste | OPERACIONAL | — |
| CODAJUSTE | NUMBER(2,0) | Código do ajuste | OPERACIONAL | — |
| VLRAJUSTE | NUMBER(12,2) | Valor do ajuste | OPERACIONAL | — |
| DTAJUSTE | DATE | Data do ajuste | OPERACIONAL | — |
| DESCAJUSTE | VARCHAR2(20) | Descrição do ajuste | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
