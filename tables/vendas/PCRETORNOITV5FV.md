# 📊 Tabela: PCRETORNOITV5FV

> **Descrição (Oracle):** Tabela que armazena os itens do pedido de brinde gerado pela package INTEGRADORA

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
| CODPROD | NUMBER(6,0) | Codigo do produto | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(16,0) | Codigo de barras | OPERACIONAL | — |
| QT | NUMBER(20,6) | Quantidade de brinde gravada pela package | OPERACIONAL | — |
| QT_FATURADA | NUMBER(20,6) | Quantidade atual de brinde na pcpedi | OPERACIONAL | — |
| CODFILIALRETIRA | VARCHAR2(2) | Codigo da Filial Retira do item | OPERACIONAL | — |
| PTABELA | NUMBER(12,6) | Preco de tabela do brinde | OPERACIONAL | — |
| NUMSEQ | NUMBER(20,0) | Numse do itemde brinde | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusao do registro na tabela | OPERACIONAL | — |
| DTALTERACAO | DATE | Data de alteração do registro na tabela | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
