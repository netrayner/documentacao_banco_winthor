# 📊 Tabela: PCCOMPLEMENTONFCE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| AMBIENTE | VARCHAR2(1) | Ambiente emissão NFCe | OPERACIONAL | — |
| CHAVENFCE | VARCHAR2(50) | Chave NFCe | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codigo Filial | OPERACIONAL | — |
| CODSTATUS | NUMBER(4,0) | Codigo Status | OPERACIONAL | — |
| DATA | DATE | Data | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Exportado | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(250) | Mensagem NFCe | OPERACIONAL | — |
| NUMCAIXA | NUMBER(6,0) | Numero do Caixa | OPERACIONAL | — |
| NUMCAIXAFISCAL | NUMBER(6,0) | Num de Serie e Caixa Fiscal | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numero da Nota | OPERACIONAL | — |
| NUMPEDECF | NUMBER(10,0) | Numerador ECF | OPERACIONAL | — |
| OPERACAO | VARCHAR2(2) | Operacao do complemento | OPERACIONAL | — |
| PROTOCOLONFCE | VARCHAR2(50) | Protocolo autorizacao | OPERACIONAL | — |
| DTHORAAUTORIZACAOSEFAZ | DATE | Data e hora de autorizacao | OPERACIONAL | — |
| XMLNFCE | CLOB | XML venda NFCE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
