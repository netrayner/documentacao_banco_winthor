# 📊 Tabela: PCRECFATURA

> **Descrição (Oracle):** Tabela para Gravação de Recebimento de Fatura.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data de Fatura. | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Funcionário Checkout. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa. | OPERACIONAL | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Série do Equipamento. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Número do Pedido ECF. | OPERACIONAL | — |
| NUMCARTAO | VARCHAR2(20) | Número do Cartão. | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor da Fatura. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do Cliente da fatura. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial da Fatura. | OPERACIONAL | — |
| NUMCUPOM | NUMBER(6,0) | Número do Cupom Fiscal. | OPERACIONAL | — |
| NSU | VARCHAR2(20) | NSU fatura. | OPERACIONAL | — |
| NUMFATURA | VARCHAR2(10) | Número da Fatura. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Dados exportados. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data da Exportação. | OPERACIONAL | — |
| VENCIMENTO | DATE | Data de Vencimento. | OPERACIONAL | — |
| DTPAGAMENTO | DATE | Data de Pagamento. | OPERACIONAL | — |
| CONSOLIDADO | VARCHAR2(1) | Consolidado. | OPERACIONAL | — |
| DESCONTO | NUMBER(10,2) | Valor desconto | OPERACIONAL | — |
| NUMFECHAMENTOMOVCX | NUMBER(10,0) | Numero de fechamento | OPERACIONAL | — |
| DTMOVIMENTOCX | DATE | Data de fechamento | OPERACIONAL | — |
| TIPOFATURA | VARCHAR2(1) | Tipo da fatura ('ARRECADACAO', 'TITULO', 'TRIBUTO') | OPERACIONAL | — |
| BANCO | VARCHAR2(1) | Nome do banco do correspodente | OPERACIONAL | — |
| VALORORIGINAL | NUMBER(10,2) | Valor original da fatura | OPERACIONAL | — |
| VALORACRESCIMO | NUMBER(10,2) | Valor de acréscimo informado no pagamento | OPERACIONAL | — |
| CODIGOBARRA | VARCHAR2(55) | Código de barras usado para pagamento | OPERACIONAL | — |
| NSUSITEF | VARCHAR2(20) | NSU da transação de pagamento | OPERACIONAL | — |
| NSUCANCELAMENTO | VARCHAR2(20) | NSU da transação de cancelamento | OPERACIONAL | — |
| NSUCBCANCELAMENTO | VARCHAR2(20) | NSU do correspondente bancário de cancelamento | OPERACIONAL | — |
| ORIGEMFATURA | VARCHAR2(1) | Origem da fatura ('WINTHOR','CORRESPONDENTE') | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Efetuada ou cancelada | OPERACIONAL | — |
| CODIGOAUTCB | VARCHAR2(40) | Código impresso no rodapé do comprovante e utilizado pra reimpressão/cancelamento; | OPERACIONAL | — |
| VALORORGINAL | NUMBER(10,2) | Sem descrição | OPERACIONAL | — |
| CODOPERRECARGACEL | NUMBER(5,0) | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
