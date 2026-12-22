# 📊 Tabela: PCCOTACAOCIAP

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCOTACAO | NUMBER(8,0) | Número da Cotação | CHAVE PRIMÁRIA (PK) | — |
| DTINIVIGENCIA | DATE | Data Inicio | OPERACIONAL | — |
| DTFIMVIGENCIA | DATE | Data Fim | OPERACIONAL | — |
| DTCADASTRO | DATE | Data da Cotação | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Código do usuário de inclusão | OPERACIONAL | — |
| CODROTINA | NUMBER(8,0) | Código da rotina | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Número do pedido de compra vinculado | OPERACIONAL | — |
| UTLPRAZOMEDFORNEC | VARCHAR2(1) | Utiliza prazo médio Fornecedor | OPERACIONAL | — |
| CODPARCELA | NUMBER(6,0) | Código Parcela geração C.Pagar Previsto | OPERACIONAL | — |
| TIPODESCARGA | VARCHAR2(1) | Tipo descarga geração do pedido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
