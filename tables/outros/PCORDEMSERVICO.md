# 📊 Tabela: PCORDEMSERVICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOS | NUMBER(6,0) | Indica o número ordem de serviço. | CHAVE PRIMÁRIA (PK) | — |
| CODCOB | VARCHAR2(4) | Indica o código de cobrança. | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | Indica o código plano de pagamento. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Indica o código do cliente. | OPERACIONAL | — |
| CODRCA | NUMBER(6,0) | Indica o código RCA. | OPERACIONAL | — |
| CODEMITENTE | NUMBER(8,0) | Indica o código emitente. | OPERACIONAL | — |
| DTCADASTRO | DATE | Indica a data de cadastro. | OPERACIONAL | — |
| SITUACAO | NUMBER(1,0) | Indica a situação OS. | OPERACIONAL | — |
| DTPREVTERM | DATE | Indica a data previsão término. . | OPERACIONAL | — |
| TIPOOS | NUMBER(6,0) | Indica o tipo OS. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Indica o código filial . | OPERACIONAL | — |
| NUMTRANSVENDASERV | NUMBER(10,0) | Indica o número da transação de venda serviços. | OPERACIONAL | — |
| NUMTRANSVENDAPROD | NUMBER(10,0) | Indica o número da transação de venda produtos. | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Indica o número do pedido de venda. | OPERACIONAL | — |
| DTFECHA | DATE | Indica a data de fechamento. | OPERACIONAL | — |
| DTCANCEL | DATE | Indica a data de cancelamento. | OPERACIONAL | — |
| MOTIVOCANCEL | VARCHAR2(200) | Indica o motivo cancelamento. | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Indica a observação da orderm de serviço. | OPERACIONAL | — |
| CODPRODPRINC | NUMBER(6,0) | Indica o código do produto principal. | OPERACIONAL | — |
| NUMSERIE | VARCHAR2(30) | Indica o código do produto principal. | OPERACIONAL | — |
| NUMOSPRIMARIA | NUMBER(6,0) | Indica o número da ordem de serviço pai. | OPERACIONAL | — |
| NUMTRANVENDACOMODATO | NUMBER(10,0) | Campo para armazenar o número de transação da remessa de comodato que é gerada ao faturar a ordem de serviço. | OPERACIONAL | — |
| NUMTRANSDEVCOMODATO | NUMBER(10,0) | Campo para armazenar o número de transação da remessa de devolução de comodato. | OPERACIONAL | — |
| REMESSACOMODATO | NUMBER(10,0) | Campo para armazenar o número da remessa de comodato que o funcionário irá instalar no cliente. | OPERACIONAL | — |
| GERADAAUTOMATIC | VARCHAR2(1) | Campo para armazenar se a ordem de serviço foi gerada automaticamente. | OPERACIONAL | — |
| NUMCONTRATOCOMODATO | NUMBER(8,0) | Campo para armazenar o número de transação da remessa de devolução de comodato. | OPERACIONAL | — |
| DATAEXPORTACAO | DATE | Armazena a data de exportação da ordem de serviço. | OPERACIONAL | — |
| KM | NUMBER(10,0) | km | OPERACIONAL | — |
| CODOSVEICULO | NUMBER(6,0) | código veiculo | OPERACIONAL | — |
| NUMNOTAPREF | NUMBER(18,0) | Número da NF da Prefeitura | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
