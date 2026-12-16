# 📊 Tabela: PCSALDORCAFORNEC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Código saldo rca/fornecedor. | CHAVE PRIMÁRIA (PK) | — |
| CODUSUR | NUMBER(4,0) | Código do usuário. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | OPERACIONAL | — |
| DTALT | DATE | Data de alteração. | OPERACIONAL | — |
| VLLIMCRED | NUMBER(10,2) | Valor do limite de crédito. | OPERACIONAL | — |
| DTINICIOVIGENCIA | DATE | Data de início da vingência. | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Data de fim da vigência. | OPERACIONAL | — |
| CODFUNCCAD | NUMBER(8,0) | Código do funcionário de cadastro. | OPERACIONAL | — |
| MOTIVO | VARCHAR2(100) | Motivo de cadastro. | OPERACIONAL | — |
| DTCRIACAO | DATE | Data da criação. | OPERACIONAL | — |
| MOTIVOALTERACAO | VARCHAR2(100) | Motivo da alteração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
