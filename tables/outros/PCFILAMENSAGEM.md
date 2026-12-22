# 📊 Tabela: PCFILAMENSAGEM

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| QTREPROCESSADO | NUMBER(1,0) | Reprocessamento | OPERACIONAL | — |
| IDMENSAGEM | NUMBER(10,0) | --usar a sequence dfseq_filamensagem pra gerar o id | CHAVE PRIMÁRIA (PK) | — |
| DATATRANSACAO | DATE | Data da transacao | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | --codigo da filial | CHAVE PRIMÁRIA (PK) | — |
| NUMCAIXA | NUMBER(4,0) | --numero do pdv | CHAVE PRIMÁRIA (PK) | — |
| NUMNOTA | NUMBER(10,0) | --numero do cupom | OPERACIONAL | — |
| SERIE | NUMBER(4,0) | --serie sefaz | OPERACIONAL | — |
| CHAVESEFAZ | VARCHAR2(44) | --chave da nota | OPERACIONAL | — |
| PROTOCOLO | VARCHAR2(20) | --protocolo | OPERACIONAL | — |
| CONTINGENCIA | VARCHAR2(100) | --indica contingencia ou nao | OPERACIONAL | — |
| IDEXTERNO | VARCHAR2(100) | --id que o pdv ou a integracao vai gerar | OPERACIONAL | — |
| STATUS | NUMBER(1,0) | --status de processamento (mandar 0) | OPERACIONAL | — |
| QTPROCESSAMENTO | NUMBER(1,0) | --qtd de vezes de processamento | OPERACIONAL | — |
| TIPODOCUMENTO | VARCHAR2(3) | Indica o tipo de venda | OPERACIONAL | — |
| TIPOOPERACAO | VARCHAR2(5) | Indica a operação | OPERACIONAL | — |
| MENSAGEM | CLOB | Campo relaciona ao xml da venda | OPERACIONAL | — |
| TIPOMENSAGEM | NUMBER(1,0) | --json ou xml | OPERACIONAL | — |
| CODIGOERRO | NUMBER(4,0) | --se erro, preencher | OPERACIONAL | — |
| DATAULTIMAALTERACAO | DATE | --data da ultima alteracao | OPERACIONAL | — |
| PDVORIGEM | VARCHAR2(20) | PDV DE LANÇAMENTO | OPERACIONAL | — |
| IDWINTHOR | VARCHAR2(100) | REPRESENTA O NUMTRANSVENDA OU NUMVALE | OPERACIONAL | — |
| SEQDOCTO | NUMBER(10,0) | CAMPO REPRESENTADO PARA INTEGRACAO CONSINCO | OPERACIONAL | — |
| TERMINAL | VARCHAR2(100) | Terminal que inseriu a linha | OPERACIONAL | — |
| DATADOCUMENTO | DATE | Data de referencia do documento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
