# 📊 Tabela: PCTROCAFVMANIF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPEDRCA | NUMBER(10,0) | Número do pedido manifesto. | OPERACIONAL | — |
| NUMPEDTV5 | NUMBER(10,0) | Número do pedido bonificado utilizado para indenizar o cliente. | OPERACIONAL | — |
| NUMPEDFAT | NUMBER(10,0) | Número do pedido já faturado que está sendo indenizado. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Código do cliente do pedido manifesto. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | RCA responsável pela troca. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto que está sendo trocado. | OPERACIONAL | — |
| QT | NUMBER(18,6) | Quantidade do produto que está sendo trocado. | OPERACIONAL | — |
| PTABELA | NUMBER(18,6) | Preço de tabela do produto que está sendo trocado. | OPERACIONAL | — |
| DTVALPROD | DATE | Data de validade do produto que está sendo trocado. | OPERACIONAL | — |
| CODPRODTROCA | NUMBER(6,0) | Código do produto que está sendo entregue. | OPERACIONAL | — |
| QTTROCA | NUMBER(18,6) | Quantidade do produt oque está sendo entregue. | OPERACIONAL | — |
| PTABELATROCA | NUMBER(18,6) | Preço de tabela do produto que está sendo entregue. | OPERACIONAL | — |
| DTVALPRODTROCA | DATE | Data de validade do produto que está sendo entregue. | OPERACIONAL | — |
| AVARIA | VARCHAR2(1) | Informa se o produto a ser trocado está avariado. | OPERACIONAL | — |
| NUMINDENIZ | NUMBER(10,0) | Número da indenizacao gerada na pcindc. | OPERACIONAL | — |
| DTDEVOL | DATE | Data da devolução. Preenchido após a entrada da mercadoria pela rotina 1303. | OPERACIONAL | — |
| MOTIVO | VARCHAR2(30) | Motivo selecionado no momento da devolução pela rotina 1303. | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Codigo de barras do produto enviado. | OPERACIONAL | — |
| CODAUXILIARTROCA | NUMBER(20,0) | Codigo de barras do produto a ser recolhido. | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Recebe o número da nota gerada na devolução. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
