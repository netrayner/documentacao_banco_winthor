# 📊 Tabela: PCBONUSIVOLUMELOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do log | OPERACIONAL | — |
| ACAO | VARCHAR2(20) | Ação do log | OPERACIONAL | — |
| NUMBONUS_ANT | NUMBER(10,0) | Numbonus_ant | OPERACIONAL | — |
| NUMBONUS | NUMBER(10,0) | Num. bônus | OPERACIONAL | — |
| CODPROD_ANT | NUMBER(8,0) | Codprod_ant | OPERACIONAL | — |
| CODPROD | NUMBER(8,0) | Codigo do produto. | OPERACIONAL | — |
| NUMLOTE_ANT | VARCHAR2(15) | Numlote_ant | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Numero do lote | OPERACIONAL | — |
| DTVALIDADE_ANT | DATE | Dtvalidade_ant | OPERACIONAL | — |
| DTVALIDADE | DATE | Dtvalidade | OPERACIONAL | — |
| TIPO_ANT | VARCHAR2(1) | Tipo_anterior | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo da entrada | OPERACIONAL | — |
| QTENTRADA_ANT | NUMBER(18,6) | Qtentrada_ant | OPERACIONAL | — |
| QTENTRADA | NUMBER(18,6) | Qt. entrada | OPERACIONAL | — |
| QTNF_ANT | NUMBER(18,6) | Qtnf_anterior | OPERACIONAL | — |
| QTNF | NUMBER(18,6) | Quantidade da Nota. | OPERACIONAL | — |
| ENDERECADO_ANT | VARCHAR2(1) | Enderecado_ant | OPERACIONAL | — |
| ENDERECADO | VARCHAR2(1) | Enderecado | OPERACIONAL | — |
| CODMOTIVO_ANT | VARCHAR2(6) | Codmotivo_ant | OPERACIONAL | — |
| CODMOTIVO | NUMBER(6,0) | Código do motivo | OPERACIONAL | — |
| DTLANCAMENTO_ANT | DATE | Dtlancamento_ant | OPERACIONAL | — |
| DTLANCAMENTO | DATE | Dtlancamento | OPERACIONAL | — |
| NUMOS_ANT | NUMBER(10,0) | Numos anterior | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | NUMERO DA OS | OPERACIONAL | — |
| CODFUNCCONFERENTE_ANT | NUMBER(8,0) | Codfuncconferente_ant | OPERACIONAL | — |
| CODFUNCCONFERENTE | NUMBER(8,0) | CODFUNCCONFERENTE | OPERACIONAL | — |
| DESCRICAOOCORRENCIA_ANT | VARCHAR2(60) | Descricaoocorrencia | OPERACIONAL | — |
| DESCRICAOOCORRENCIA | VARCHAR2(60) | Descricaoocorrencia | OPERACIONAL | — |
| OCORRENCIAAUTORIZADA_ANT | VARCHAR2(1) | Ocorrenciaautorizada_ant | OPERACIONAL | — |
| OCORRENCIAAUTORIZADA | VARCHAR2(1) | OCORRENCIAAUTORIZADA | OPERACIONAL | — |
| VMACHINE | VARCHAR2(64) | Maquina do user | OPERACIONAL | — |
| VPROGRAM | VARCHAR2(48) | Programa usado | OPERACIONAL | — |
| VTERMINAL | VARCHAR2(30) | Terminal do user | OPERACIONAL | — |
| VOSUSER | VARCHAR2(30) | Usuário resp. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
