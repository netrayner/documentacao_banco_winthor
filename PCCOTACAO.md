# 📊 Tabela: PCCOTACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCOTACAO | NUMBER(8,0) | Indica o número cotação. | CHAVE PRIMÁRIA (PK) | — |
| DTINIVIGENCIA | DATE | Indica a data de início para vigência da cotação. | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Indica a data final para vigência da cotação. | OPERACIONAL | — |
| DTCADASTRO | DATE | Indica a data cadastro. | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Indica o código usuário lançamento. | OPERACIONAL | — |
| CODROTINA | NUMBER(8,0) | Indica o código da rotina. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o pedido de compra gerado. | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Tipo de embalagem dos produtos(Master ou Vendas). | OPERACIONAL | — |
| UTLPRAZOMEDFORNEC | VARCHAR2(1) | Utiliza prazo de pagamento como critico de desempate | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo de pedido de compra. | OPERACIONAL | — |
| TIPOBONIFIC | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
