# 📊 Tabela: PCFRETEVEICULO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVEICULO | NUMBER(4,0) | Código do veículo. | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Código do carregamento. | OPERACIONAL | — |
| QTPED | NUMBER(4,0) | Qtde. Pedidos entregues. | OPERACIONAL | — |
| VLTOTAL | NUMBER(14,2) | Vl. total dos pedidos entregues. . | OPERACIONAL | — |
| EXTRA | NUMBER(14,2) | Vl. extras para o cálculo de frete. | OPERACIONAL | — |
| PEDAGIO | NUMBER(14,2) | Valor de pedágio. | OPERACIONAL | — |
| VLTOTALFRETE | NUMBER(14,2) | Valor final do frete. | OPERACIONAL | — |
| DTFRETE | DATE | Data de geração do frete. | OPERACIONAL | — |
| DTALTFRETE | DATE | Data de alteração do frete. | OPERACIONAL | — |
| ROTINA | VARCHAR2(40) | Rotina geradora do frete. | OPERACIONAL | — |
| USUARIO | VARCHAR2(30) | Usuário gerador do frete. | OPERACIONAL | — |
| DESCARGA | NUMBER(14,2) | Valor de descarga. | OPERACIONAL | — |
| VLFIXO | NUMBER(14,2) | Valor fixo de entrega da carga. | OPERACIONAL | — |
| VLPED | NUMBER(14,2) | Valor de entrega por pedido. | OPERACIONAL | — |
| RECNUM | NUMBER(8,0) | Número de lançamento. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Número da filial do pedido. | OPERACIONAL | — |
| VLGRIS | NUMBER(14,2) | Valor Gris do Veículo. | OPERACIONAL | — |
| VLSEGURO | NUMBER(14,2) | Valor do seguro do veiculo. | OPERACIONAL | — |
| PESOVSVALORKG | NUMBER(14,2) | Peso em relação ao valor kg transportado. | OPERACIONAL | — |
| OBSFRETE | VARCHAR2(4000) | Observação de frete veículo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
