# 📊 Tabela: PCREINFR2055I

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2055C_ID | NUMBER(8,0) | Identificador R2055 cabeçalho | CHAVE ESTRANGEIRA (FK) | [PCREINFR2055C](PCREINFR2055C.md) |
| STATUS | VARCHAR2(100) | Status | OPERACIONAL | — |
| FORMATRIBPRODRURAL | VARCHAR2(1) | Forma de tributação para Produtores Rurais | OPERACIONAL | — |
| INDAQPRODRURAL | VARCHAR2(1) | Indicativo da aquisição da produção rural | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Numero de transação da nota | OPERACIONAL | — |
| VLRTOTALNOTA | NUMBER(12,2) | Valor total da nota | OPERACIONAL | — |
| VLRCONTRIBPREVDESC | NUMBER(12,2) | Valor da contribuição previdencial descontada | OPERACIONAL | — |
| VLRCONTRIBBENCONC | NUMBER(12,2) | Valor da contribuição do beneficio concedido | OPERACIONAL | — |
| VLRCONTRIBSENAR | NUMBER(12,2) | Valor contribuição SENAR | OPERACIONAL | — |
| VLRPROCESSO | NUMBER(12,2) | Valor do processo | OPERACIONAL | — |
| CODFORNEC | NUMBER(8,0) | Código do Fornecedor | OPERACIONAL | — |
| RETIFICACAO | VARCHAR2(1) | Controle de processo em retificação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
