# 📊 Tabela: PCPRESTTEMP

> **Descrição (Oracle):** Tabela Temporária de Títulos de Contas a Receber

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDTITULO | NUMBER(6,0) | Recebe o identificador do título. | CHAVE PRIMÁRIA (PK) | — |
| TIPOINTEGRACAO | VARCHAR2(1) | Recebe o código do tipo de integração. | OPERACIONAL | — |
| INTEGRADORA | NUMBER(6,0) | Recebe o código da integradora de dados. | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Recebe o código do cliente. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Recebe o código do RCA. | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Recebe o valor do título. | OPERACIONAL | — |
| DTEMISSAO | DATE | Recebe a data do título. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Recebe o código de cobrança. | OPERACIONAL | — |
| NOSSONUMBCO | VARCHAR2(30) | Recebe o valor do nosso número. | OPERACIONAL | — |
| VLTXBOLETO | NUMBER(12,2) | Valor de Taxa de Boleto. | OPERACIONAL | — |
| IDPONTOVENDA | NUMBER(10,0) | ID de Ponto de Venda para Integração APLIC. | OPERACIONAL | — |
| NUMPEDWEB | NUMBER(10,0) | Número do pedido na web | OPERACIONAL | — |
| CODPLPAG | NUMBER(4,0) | código do plano de pagamento | OPERACIONAL | — |
| CODAUTTEF | VARCHAR2(20) | código de autorização do cartão | OPERACIONAL | — |
| PRESTTEF | VARCHAR2(2) | número da prest do cartão | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Número da prest do contas a receber | OPERACIONAL | — |
| NSUTEF | VARCHAR2(15) | Número do NSU (transação com cartão de crédito) | OPERACIONAL | — |
| DTINCLUSAO | DATE | Data de inclusão do registro | OPERACIONAL | — |
| DTTRANSACAOCC | DATE | Data da transação do cartão do crédito | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento | OPERACIONAL | — |
| CONFIRMADO | VARCHAR2(1) | Confirmado a forma de pagamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
