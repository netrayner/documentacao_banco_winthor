# 📊 Tabela: PCPRECARREG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPRECAR | NUMBER(8,0) | Número do pré-carga | CHAVE PRIMÁRIA (PK) | — |
| DTSAIDA | DATE | Data de saída da pré-carga | OPERACIONAL | — |
| CODMOTORISTA | NUMBER(8,0) | Código do motorista | OPERACIONAL | — |
| CODVEICULO | NUMBER(4,0) | Código do veículo | OPERACIONAL | — |
| TOTPESO | NUMBER(12,4) | Total do peso da pré-carga | OPERACIONAL | — |
| TOTVOLUME | NUMBER(12,4) | Total do volume da pré-carga | OPERACIONAL | — |
| VLTOTAL | NUMBER(12,4) | Valor total da pré-carga | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Código do funcionário que fechou a pré-carga | OPERACIONAL | — |
| DTFECHA | DATE | Data do fechamento da pré-carga | OPERACIONAL | — |
| DESTINO | VARCHAR2(20) | Destino principal | OPERACIONAL | — |
| NUMNOTAS | NUMBER(4,0) | Número de notas fiscais da pré-carga | OPERACIONAL | — |
| PREVCHEQ | DATE | Data de previsão de entrega | OPERACIONAL | — |
| DTRETORNO | DATE | Data de retorno da entrega | OPERACIONAL | — |
| CODCONF | NUMBER(8,0) | Código do conferente | OPERACIONAL | — |
| CODFUNCMON | NUMBER(8,0) | Código do montador da pré-carga | OPERACIONAL | — |
| DATAMON | DATE | Data de montagem da pré-carga | OPERACIONAL | — |
| QTITENS | NUMBER(4,0) | Quantidade de itens na pré-carga | OPERACIONAL | — |
| DTSAIDAVEICULO | DATE | Data de saída do veículo | OPERACIONAL | — |
| CODROTAPRINC | NUMBER(4,0) | Código da rota principal | OPERACIONAL | — |
| QTPEDIDOS | NUMBER(4,0) | Quantidade de pedidos | OPERACIONAL | — |
| OBSFRETE | VARCHAR2(4000) | Observação de frete | OPERACIONAL | — |
| CODTIPOVEICULO | NUMBER(3,0) | Código do tipo do veículo | OPERACIONAL | — |
| OBSDESTINO | VARCHAR2(80) | Observação do destino | OPERACIONAL | — |
| NUMPEDTV10 | NUMBER(10,0) | Número do pedido TV10 gerado para transferir os produtos | OPERACIONAL | — |
| NUMONDA | NUMBER(18,6) | Indica o número da onda | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
