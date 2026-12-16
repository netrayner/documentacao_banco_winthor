# 📊 Tabela: PCFILAMENSAGEMHISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDMENSAGEM | NUMBER(10,0) | Idmensagem | OPERACIONAL | — |
| DATATRANSACAO | DATE | Datatransacao | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Codfilial da venda | OPERACIONAL | — |
| NUMCAIXA | VARCHAR2(4) | Numcaixa da venda | OPERACIONAL | — |
| NUMNOTA | NUMBER(10,0) | Numnota da venda | OPERACIONAL | — |
| SERIE | NUMBER(4,0) | Serie da venda | OPERACIONAL | — |
| CHAVESEFAZ | VARCHAR2(44) | Chavesefaz | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(20) | Protocolo | OPERACIONAL | — |
| CONTINGENCIA | VARCHAR2(1) | Contingencia da venda | OPERACIONAL | — |
| IDEXTERNO | VARCHAR2(100) | Idexterno | OPERACIONAL | — |
| STATUS | NUMBER(1,0) | Status da venda | OPERACIONAL | — |
| QTPROCESSAMENTO | NUMBER(1,0) | Qtprocessamento | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(3) | Tipodocumento de venda | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(5) | Tipooperacao | OPERACIONAL | — |
| MENSAGEM | CLOB | Mensagem de venda | OPERACIONAL | — |
| TIPOMENSAGEM | NUMBER(1,0) | Tipomensagem | OPERACIONAL | — |
| CODIGOERRO | NUMBER(4,0) | Codigoerro | OPERACIONAL | — |
| DATAULTIMAALTERACAO | DATE | Dataultimaalteracao | OPERACIONAL | — |
| PDVORIGEM | VARCHAR2(20) | PDVORIGEM da venda | OPERACIONAL | — |
| DATAFATURAMENTO | DATE | Datafaturamento | OPERACIONAL | — |
| IDWINTHOR | VARCHAR2(100) | REPRESENTA O NUMTRASNVENDA CASOS PARA VENDA OU NUMVALE PARA CASO DE SANG OU SUP | OPERACIONAL | — |
| SEQDOCTO | NUMBER(10,0) | CAMPO REPRESENTADO A INTEGRACAO CONSINCO | OPERACIONAL | — |
| VERSAOFATURAMENTO | VARCHAR2(20) | Versão do servidor de faturamento | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal que inseriu a linha | OPERACIONAL | — |
| DATADOCUMENTO | DATE | Data de referencia do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
