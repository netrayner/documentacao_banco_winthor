# 📊 Tabela: PCRETORNOCTV5FV

> **Descrição (Oracle):** Tabela que armazena cabecalho de pedido de brinde gerado pela package INTEGRADORA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido do palm | OPERACIONAL | — |
| DTABERTURAPEDPALM | DATE | Data completa do pedido no palm | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Codigo do rca | OPERACIONAL | — |
| CGCCLI | VARCHAR2(18) | Cnpj ou cpf do cliente | OPERACIONAL | — |
| NUMPEDORIGEM | NUMBER(10,0) | Numero do pedido TV1 que gerou o brinde | OPERACIONAL | — |
| NUMPEDTV5 | NUMBER(10,0) | Numero do pedido TV5 gerado | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Codigo do cliente | OPERACIONAL | — |
| RETORNO | NUMBER(4,0) | Retorno | OPERACIONAL | — |
| POSICAO_ATUAL | VARCHAR2(1) | Posição atual do pedido de brinde | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo da Filial do Pedido | OPERACIONAL | — |
| CODFILIALNF | VARCHAR2(2) | Codigo da Filial NF do Pedido | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Codigo da Filial Retira do Pedido | OPERACIONAL | — |
| DTENTREGA | DATE | Data de entrega do pedido | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusao do registro na tabela | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração do registro na tabela | OPERACIONAL | — |
| GERARBRINDEPEDBONIFIC | VARCHAR2(1) | GERARBRINDEPEDBONIFIC | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
