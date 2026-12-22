# 📊 Tabela: PCFULFILLMENTLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| TRANSACAOLOG | NUMBER(14,0) | ID da tabela de log | CHAVE PRIMÁRIA (PK) | — |
| TIPOENDPOINT | VARCHAR2(14) | Se end-point de importacao = IMPORTACAO, se end-point de cancelamento = CANCELAMENTO | OPERACIONAL | — |
| EMPRESA | VARCHAR2(20) | Tag marketplace da chamada do endpoint | OPERACIONAL | — |
| DTMOVLOG | TIMESTAMP(6) | Data e hora da importação/cancelamento | OPERACIONAL | — |
| XMLBASE64 | CLOB | XML em Base64 (somente para importação) | OPERACIONAL | — |
| CHAVENFE | VARCHAR2(50) | Chave NFe da nota importada | OPERACIONAL | — |
| TIPONAT | VARCHAR2(60) | Natureza da operação da nota importada | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(8) | ENTRADA / SAÍDA | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Ref. PCNFSAID.NUMTRANSVENDA | OPERACIONAL | — |
| STATUS | VARCHAR2(14) | Status retornado pela chamada do endpoint | OPERACIONAL | — |
| MENSAGEMRETORNO | CLOB | Mensagem de retorno/falha do serviço | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Ref. PCNFENT.NUMTRANSENT | OPERACIONAL | — |
| CNPJEMITENTE | VARCHAR2(18) | CNPJ emitente | OPERACIONAL | — |
| NOMEEMITENTE | VARCHAR2(60) | Nome do emitente | OPERACIONAL | — |
| CNPJDESTINATARIO | VARCHAR2(18) | CNPJ destinatário | OPERACIONAL | — |
| NOMEDESTINATARIO | VARCHAR2(60) | Nome do destinatário | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
