# 📊 Tabela: PCBENEFICESTOQUE

> **Descrição (Oracle):** abela de Estoque do Beneficiamento (

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE PRIMÁRIA (PK) | [PCFILIAL](../core/PCFILIAL.md) |
| CODFORNEC | NUMBER(10,0) | Código do fornecedor | CHAVE PRIMÁRIA (PK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODPROD | NUMBER(10,0) | Código do produto | CHAVE PRIMÁRIA (PK) | [PCPRODUT](../core/PCPRODUT.md) |
| QTDEPOSSETERCEIRO | NUMBER(18,6) | Quantidade de materia prima em posse de terceiro | OPERACIONAL | — |
| QTDESOBRAMP | NUMBER(18,6) | Quantidade de sobra de materia prima | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
