# 📊 Tabela: PCESTTRANSITO

> **Descrição (Oracle):** Tabela de estoque em trânsito por empresa

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| POSSECODFORNEC | NUMBER(6,0) | Código fornecedor da empresa que está de posse da mercadoria | CHAVE PRIMÁRIA (PK) | — |
| QTTRANSITO | NUMBER(22,8) | Qtde. que está sob a posse desse fornecedor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
