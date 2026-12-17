# 📊 Tabela: PCHISTESTTRANSITO

> **Descrição (Oracle):** Tabela de históricos do estoque em trânsito por data e empresa

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do histórico | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| POSSECODFORNEC | NUMBER(6,0) | Código do fornecedor (empresa) que está de posse da mercadoria | CHAVE PRIMÁRIA (PK) | — |
| QTTRANSITO | NUMBER(22,8) | Quantidade em Trânsito definido por CNPJ | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
