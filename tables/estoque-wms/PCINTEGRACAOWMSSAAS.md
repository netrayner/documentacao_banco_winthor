# 📊 Tabela: PCINTEGRACAOWMSSAAS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| NUMDOCWINTHOR | NUMBER(14,0) | Número do documento do winthor | OPERACIONAL | — |
| TIPODOCWINTHOR | VARCHAR2(20) | Tipo de documento do winthor | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Numero de carregamento | OPERACIONAL | — |
| NUMDOCWMSSAAS | NUMBER(14,0) | Número de documento integrado no Saas | OPERACIONAL | — |
| DTFILAINTEGRACAO | DATE | Data que o documento foi disponibilizado na fila. | OPERACIONAL | — |
| DTINTEGRACAO | DATE | Data de integração no WMS Saas | OPERACIONAL | — |
| DATADOCWINTHOR | DATE | Data do documento no winthor | OPERACIONAL | — |
| DTFIMSEPARACAO | DATE | Data do fim da separação | OPERACIONAL | — |
| DTCANCELAMENTO | DATE | Data do cancelamento da integração | OPERACIONAL | — |
| LIBERADOINTEGRACAO | VARCHAR2(2) | Librado para integração | OPERACIONAL | — |
| TIPOINTEGRACAO | VARCHAR2(20) | Tipo de integração | OPERACIONAL | — |
| CODCLI | NUMBER(12,0) | Código do cliente | OPERACIONAL | — |
| DTENTREGA | DATE | Data da entrega do documento | OPERACIONAL | — |
| OBS | VARCHAR2(500) | Observação do pedido | OPERACIONAL | — |
| TIPOGERACAODOC | VARCHAR2(20) | Tipo de geração do documente (COMPLETO, FRACIONADO ou CAIXA) | OPERACIONAL | — |
| TOTVOLUME | NUMBER(18,6) | Total de volumes separados | OPERACIONAL | — |
| FATURAMENTOCONFIRMADOWMS | VARCHAR2(2) | Indica se o documento teve o faturamento confirmado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
