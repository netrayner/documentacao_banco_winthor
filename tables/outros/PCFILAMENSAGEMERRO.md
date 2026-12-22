# 📊 Tabela: PCFILAMENSAGEMERRO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDMENSAGEM | NUMBER(10,0) | Idmensagem da venda | OPERACIONAL | — |
| DATATRANSACAO | DATE | Datatransacao da venda | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codfilial da venda | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Numcaixa da venda | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Número da nota | OPERACIONAL | — |
| SERIE | NUMBER(4,0) | Serie da nota | OPERACIONAL | — |
| CHAVESEFAZ | VARCHAR2(44) | Chavesefaz da nota | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(20) | Protocolo da venda | OPERACIONAL | — |
| CONTINGENCIA | VARCHAR2(1) | Contingencia da venda | OPERACIONAL | — |
| IDEXTERNO | VARCHAR2(100) | Idexterno do pdv que realizou a venda | OPERACIONAL | — |
| STATUS | NUMBER(1,0) | Status relacionado ao processamento da venda | OPERACIONAL | — |
| QTPROCESSAMENTO | NUMBER(1,0) | Qtprocessamento da venda | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(3) | Tipodocumento para indentificar o tipo de operação no pdv | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(5) | Tipooperacao da venda | OPERACIONAL | — |
| MENSAGEM | CLOB | Mensagem dados da venda | OPERACIONAL | — |
| TIPOMENSAGEM | NUMBER(1,0) | Tipomensagem relacionado qual tipo de dado que está dentro do campo mensagem | OPERACIONAL | — |
| CODIGOERRO | NUMBER(4,0) | Codigoerro | OPERACIONAL | — |
| DATAULTIMAALTERACAO | DATE | Dataultimaalteracao | OPERACIONAL | — |
| PDVORIGEM | VARCHAR2(20) | Pdvorigem | OPERACIONAL | — |
| REPROCESSADO | VARCHAR2(3) | Reprocessado | OPERACIONAL | — |
| QTREPROCESSADO | NUMBER(1,0) | Qtreprocessado | OPERACIONAL | — |
| SEQDOCTO | NUMBER(10,0) | CAMPO REPRESENTADO A INTEGRACAO CONSINCO | OPERACIONAL | — |
| VERSAOFATURAMENTO | VARCHAR2(20) | Versão do servidor de faturamento | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal que inseriu a linha | OPERACIONAL | — |
| DATADOCUMENTO | DATE | Data de referencia do documento | OPERACIONAL | — |
| DETALHE | CLOB | Detalhe relacionado ao erro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
