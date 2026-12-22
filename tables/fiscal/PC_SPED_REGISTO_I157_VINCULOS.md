# 📊 Tabela: PC_SPED_REGISTO_I157_VINCULOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Chave Primária artificial | CHAVE PRIMÁRIA (PK) | — |
| CODPLANOCONTA | NUMBER(5,0) | Chave Estrangeira Composta, é referente ao plano de contas em exercício atual. | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| CODREDUZIDO_PC | VARCHAR2(12) | Chave Estrangeira Composta, é referente ao plano de contas em exercício atual. | CHAVE ESTRANGEIRA (FK) | [PCMODELOPC](../outros/PCMODELOPC.md) |
| ANO_VINCULADO | NUMBER(4,0) | Ano anterior ao ano plano de contas do exercício atual. | OPERACIONAL | — |
| CODPLANOCONTA_VINCULADO | NUMBER(5,0) | Referente ao plano de contas do exercício anterior. | OPERACIONAL | — |
| CODREDUZIDO_PC_VINCULADO | VARCHAR2(12) | Referente ao plano de contas do exercício anterior. | OPERACIONAL | — |
| CODGRUPOFILIAL_VINCULADOR | NUMBER(5,0) | Referente ao grupo de filiais dono desta linha no registro. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
