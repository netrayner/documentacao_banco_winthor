# 📊 Tabela: PCSPEDECFM312

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| IDM310 | NUMBER(22,0) | ID da conta contábil relacionada ao lançamento da parte A do LALUR | CHAVE ESTRANGEIRA (FK) | [PCSPEDECFM310](PCSPEDECFM310.md) |
| NUMLCTO | VARCHAR2(50) | Número do Lançamento Descrito na ECD (Escrituração Contábil Digital) | OPERACIONAL | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro no banco de dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
