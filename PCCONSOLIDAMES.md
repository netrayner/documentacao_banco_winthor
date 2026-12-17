# 📊 Tabela: PCCONSOLIDAMES

> **Descrição (Oracle):** Tabela de consolidação de movimentação de produtos por período.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TIPO | VARCHAR2(1) | Define o tipo de consolidação: PCAUXPROD = "P", PCAUXCLI = "C", PCAUXFOR = "F", VENDA = "V" | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(9,0) | Codigo definido pelo tipo de consolidação. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial consolidado. | CHAVE PRIMÁRIA (PK) | — |
| MES | NUMBER(2,0) | Mês consolidado. | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano consolidado. | CHAVE PRIMÁRIA (PK) | — |
| QTVENDA | NUMBER(22,6) | Quantidade venda consolidado no período. | OPERACIONAL | — |
| VLVENDA | NUMBER(22,6) | Valor da venda consolidado no período. | OPERACIONAL | — |
| VLCOMPRA | NUMBER(22,6) | Valor da compra consolidado no período. | OPERACIONAL | — |
| QTPRODUZIDA | NUMBER(22,6) | Quantidade Produzida. | OPERACIONAL | — |
| QTCOMPRA | NUMBER(22,6) | Quantidade compra por mês | OPERACIONAL | — |
| QTDEVFORNECEDOR | NUMBER(22,6) | Quantidade de devolução a fornecedor por mês | OPERACIONAL | — |
| QTDEVCLIENTE | NUMBER(22,6) | Quantidade de devolução de cliente | OPERACIONAL | — |
| VLULTENTMES | NUMBER(18,6) | Média do valor da última entrada | OPERACIONAL | — |
| VLPONDSAIDMES | NUMBER(18,6) | Média ponderada das vendas no período | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
