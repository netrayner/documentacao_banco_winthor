# 📊 Tabela: PCDETALHECUPOM

> **Descrição (Oracle):** Tabela de detalhe do documentos emitidos no cupom fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Cdigo da filial. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do caixa. | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(4,0) | número do ecf. | OPERACIONAL | — |
| COO | NUMBER(6,0) | contador de ordem de operação. | OPERACIONAL | — |
| CCF | NUMBER(6,0) | contador de cupom fiscal. | OPERACIONAL | — |
| GNF | NUMBER(6,0) | contador geral não fiscal. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | código de cobrança. | OPERACIONAL | — |
| VALORPAGO | NUMBER(12,2) | valor pago. | OPERACIONAL | — |
| INDICADORESTORNO | VARCHAR2(1) | indicador de estorno. | OPERACIONAL | — |
| VALORESTORNO | NUMBER(12,2) | valor do estorno. | OPERACIONAL | — |
| EXPORTOU | VARCHAR2(1) | exportado. | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de sangria ou suprimento. | OPERACIONAL | — |
| DATA | DATE | Data do lançamento. | OPERACIONAL | — |
| IMPORTADO | VARCHAR2(1) | Importado [S]sim [N]não | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco. | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do funcionario | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(48) | ROTINA QUE GRAVOU A INFORMACAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
