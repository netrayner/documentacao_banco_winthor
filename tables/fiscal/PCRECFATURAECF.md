# 📊 Tabela: PCRECFATURAECF

> **Descrição (Oracle):** Tabela para Armazenar as informações de recebimento softcred

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMCUPOM | NUMBER(10,0) | Número do cupom. | CHAVE PRIMÁRIA (PK) | — |
| NUMSERIEEQUIP | VARCHAR2(30) | Número de série. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Data. | CHAVE PRIMÁRIA (PK) | — |
| CODFUNCCX | NUMBER(10,0) | Código do funcionário. | CHAVE PRIMÁRIA (PK) | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de venda. | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Número do Pedido. | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Número do Caixa. | CHAVE PRIMÁRIA (PK) | — |
| NSU | VARCHAR2(20) | Número de Sequência Único. | OPERACIONAL | — |
| NUMFATURA | VARCHAR2(10) | Número da Fatura. | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor da Fatura. | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Exportado. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data de Exportação. | OPERACIONAL | — |
| VENCIMENTO | DATE | Data de Vencimento da fatura. | OPERACIONAL | — |
| DTPAGAMENTO | DATE | Data de pagamento da fatura. | OPERACIONAL | — |
| DESCONTO | NUMBER(10,2) | Desconto na fatura. | OPERACIONAL | — |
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
