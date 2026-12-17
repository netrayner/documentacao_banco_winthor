# 📊 Tabela: PCESTENDERECOI

> **Descrição (Oracle):** Controle de lote por endereço

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODROTINA | NUMBER(6,0) | Código da rotina | OPERACIONAL | — |
| CODUMA | NUMBER(16,0) | Código U.M.A. | OPERACIONAL | — |
| DTENTRADA | DATE | Data de entrada | OPERACIONAL | — |
| CODPROD | NUMBER(16,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| CODENDERECO | NUMBER(16,0) | Código do endereço | CHAVE PRIMÁRIA (PK) | — |
| NUMLOTE | VARCHAR2(20) | Número do lote | CHAVE PRIMÁRIA (PK) | — |
| DTVAL | DATE | Data de validade | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(20,8) | Quantidade | OPERACIONAL | — |
| CODROTINAALT | NUMBER(6,0) | Código da rotina de alteração | OPERACIONAL | — |
| DTALT | DATE | Data de alteração | OPERACIONAL | — |
| CODFUNCALT | NUMBER(8,0) | Código do funcionário que alterou | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
