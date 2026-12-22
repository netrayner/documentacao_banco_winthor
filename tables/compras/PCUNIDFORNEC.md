# 📊 Tabela: PCUNIDFORNEC

> **Descrição (Oracle):** Tabela de Unidade de Venda X Unidade do Fornecedor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornecedoreso. | CHAVE PRIMÁRIA (PK) | — |
| UNIDADE | VARCHAR2(2) | Indica a unidade de venda do produto. | CHAVE PRIMÁRIA (PK) | — |
| CODUNIDFORNEC | VARCHAR2(20) | Indica a unidade de venda do produto usado pelo fornecedor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
