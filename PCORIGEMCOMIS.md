# 📊 Tabela: PCORIGEMCOMIS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido no Winthor | OPERACIONAL | — |
| ORIGEMPED | VARCHAR2(1) | Origem do pedido, se 'T' Telemarketing, se  'F' Força de vendas, se 'W' Web | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do Produto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código de barras auxiliar | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Sequência de inserção | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do pedido | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Número da região onde o preço foi validado | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Percentual de comissão apurado | OPERACIONAL | — |
| PERDESC | NUMBER(18,6) | Percentual de desconto concedido pelo RCA | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código da cobrança | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Código do Plano de pagamento | OPERACIONAL | — |
| CODROTINACOMIS | VARCHAR2(4) | Rotina utilizada para lançamento do percentual de comissão | OPERACIONAL | — |
| CODCOMIS | NUMBER(8,0) | Código do registro da comissão validada | OPERACIONAL | — |
| TIPOCOMISSAO | VARCHAR2(1) | Tipo de comissão da pcprodut | OPERACIONAL | — |
| TIPOVEND | VARCHAR2(2) | tipo venda da pcusuari | OPERACIONAL | — |
| TIPOVENDA | VARCHAR2(2) | tipo venda do plano de pagamento | OPERACIONAL | — |
| CODLINHAPROD | NUMBER(6,0) | codigo de linha do produto | OPERACIONAL | — |
| TIPOAVALIACAOCOMISSAO | NUMBER(2,0) | Registra o valor do Parâmetro 2273 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| ORDEMAVALIACAOCOMISSAORCA | NUMBER(2,0) | Registra o valor do Parâmetro 1185 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| USACOMISSAOPORRCA | VARCHAR2(1) | Registra o valor do Parâmetro 1266 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| USACOMISSAOPORCLIENTE | VARCHAR2(1) | Registra o valor do Parâmetro 1265 da  rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| USACOMISSAOPORLINHAPROD | VARCHAR2(1) | Registra o valor do Parâmetro 1103 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| COMISSAORCATIPOVENDA | VARCHAR2(1) | Registra o valor do Parâmetro 1514 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| CONSIDERARCOMISSAOZERO | VARCHAR2(1) | Registra o valor do Parâmetro 2220 da rotina 132 no momento do cálculo da comissão | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusao do registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
