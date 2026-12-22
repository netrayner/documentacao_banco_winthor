# 📊 Tabela: PCPEDIDOLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido de compra | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor | OPERACIONAL | — |
| DTEMISSAO | DATE | Data de emissão do pedido de compra | OPERACIONAL | — |
| DTPREVENT | DATE | Data de previsão de entrega | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,2) | Valor total do pedido | OPERACIONAL | — |
| TIPOEMBALAGEMPEDIDO | VARCHAR2(1) | Respresenta se o pedido(cabeçalho) esta na unidade master ou venda | OPERACIONAL | — |
| CODCOMPRADOR | NUMBER(8,0) | Código do comprador | OPERACIONAL | — |
| NOMECOMPRADOR | VARCHAR2(40) | Nome do comprador | OPERACIONAL | — |
| FORNECEDOR | VARCHAR2(60) | Nome do fornecedor | OPERACIONAL | — |
| CONTATO | VARCHAR2(60) | Contato do fornecedor | OPERACIONAL | — |
| NUMNEGOCIACAO | NUMBER(12,0) | Número da negociação | OPERACIONAL | — |
| VLVERBA | NUMBER(14,2) | Valor da verba | OPERACIONAL | — |
| TELFAB | VARCHAR2(20) | Telefone do fornecedor | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| VLENTREGUE | NUMBER(12,2) | Valor dos itens já entregues | OPERACIONAL | — |
| OBS4 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| OBS2 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| OBS3 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| BLOQUEIO | VARCHAR2(1) | Fornecedor bloqueado | OPERACIONAL | — |
| OBS5 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| OBS6 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| OBS7 | VARCHAR2(100) | Observação | OPERACIONAL | — |
| CODMOEDA | NUMBER(6,0) | Código moeda | OPERACIONAL | — |
| COTACAO | NUMBER(18,6) | Número da cotação | OPERACIONAL | — |
| VLFRETE | NUMBER(12,2) | Valor do frete | OPERACIONAL | — |
| FRETE | VARCHAR2(1) | Representa se o frete é FOB ou CIF | OPERACIONAL | — |
| TIPOBONIFIC | VARCHAR2(2) | Representa o tipo da bonificação do pedido | OPERACIONAL | — |
| MOTIVO | VARCHAR2(60) | Motivo do cancelamento | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Código do uuário que fez o cancelamento | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(40) | Nome do programa que executou o cancelamento | OPERACIONAL | — |
| DTCANCEL | DATE | Data do cancelamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
