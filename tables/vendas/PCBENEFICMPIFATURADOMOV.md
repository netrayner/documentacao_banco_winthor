# 📊 Tabela: PCBENEFICMPIFATURADOMOV

> **Descrição (Oracle):** abela de Movimentação de Pedidos Faturados (

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(10,0) | Código do fornecedor | CHAVE ESTRANGEIRA (FK) | [PCFORNEC](../core/PCFORNEC.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| QTRETORNO | NUMBER(18,6) | Quantidade retornada da beneficiadora | OPERACIONAL | — |
| QTSOBRA | NUMBER(18,6) | Quantidade de sobra na beneficiadora | OPERACIONAL | — |
| QTRETORNOSOBRA | NUMBER(18,6) | Quantidade de sobra retornada | OPERACIONAL | — |
| QTRETORNOPERDA | NUMBER(18,6) | Quantidade de perda retornada | OPERACIONAL | — |
| QTRETORNOSOBRADEVOLVIDA | NUMBER(18,6) | Quantidade de sobra devolvida | OPERACIONAL | — |
| CODUSUARIO | NUMBER(10,0) | Matricula usuario da entrada | OPERACIONAL | — |
| CODBENEFAGRUAPADO | NUMBER(10,0) | Código agrupador de itens faturado | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
