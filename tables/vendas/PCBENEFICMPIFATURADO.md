# 📊 Tabela: PCBENEFICMPIFATURADO

> **Descrição (Oracle):** Tabela de Pedidos Faturados

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFORNEC | NUMBER(10,0) | Código do fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| QTMATERIAPRIMA | NUMBER(18,6) | Quantidade materia prima utilizada | OPERACIONAL | — |
| QTSOBRAUTILIZADA | NUMBER(18,6) | Quantidade sobra utilizada | OPERACIONAL | — |
| QTRETORNO | NUMBER(18,6) | Quantidade retornada da beneficiadora | OPERACIONAL | — |
| QTRETORNOSOBRA | NUMBER(18,6) | Quantidade de sobra retornada | OPERACIONAL | — |
| QTRETORNOPERDA | NUMBER(18,6) | Quantidade de perda retornada | OPERACIONAL | — |
| CODBENEFAGRUAPADO | NUMBER(10,0) | Código agrupador de itens faturado | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
