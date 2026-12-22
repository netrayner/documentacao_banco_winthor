# 📊 Tabela: PCPRODBENEFICIADO

> **Descrição (Oracle):** Cadastro de Estoque de Comodato por Cliente.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de beneficiamento | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do Produto Beneficiado | CHAVE PRIMÁRIA (PK) | — |
| QT | NUMBER(14,8) | Quantidade de produto beneficiado | OPERACIONAL | — |
| PUNIT | NUMBER(18,6) | Preço unitário do produto beneficiado | OPERACIONAL | — |
| QTENTREGUE | NUMBER(14,8) | Quantidade entregue de produtos beneficiados | OPERACIONAL | — |
| CODESTRUTURA | NUMBER(6,0) | Campo para armazenar a fórmula que foi utlizada para na sugestão de insumos. | OPERACIONAL | — |
| QTPERDA | NUMBER(14,8) | Quantidade de perda do produto  beneficiado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
