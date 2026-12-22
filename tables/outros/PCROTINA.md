# 📊 Tabela: PCROTINA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(6,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOMEROTINA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| ACAO | VARCHAR2(250) | Sem descrição | OPERACIONAL | — |
| AJUDA | VARCHAR2(1000) | Sem descrição | OPERACIONAL | — |
| CODMODULO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODSUBMODULO | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| LOG | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMSEQ | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| NIVEL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| NUMULTVERSAO | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| DTULTVERSAO | DATE | Sem descrição | OPERACIONAL | — |
| EXIBIRMENU | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QTUTILIZACAO | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| DTULTUTILIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| DTPRIUTILIZACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCULTUTIL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DATAEXE | DATE | Sem descrição | OPERACIONAL | — |
| AUTMENU | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| VERSAOCOMPLETA | VARCHAR2(20) | Indica a versão da rotina.\|Campo do tipo caracter, de tamanho 20. | OPERACIONAL | — |
| UTILIZACONTROLEBIOMETRICO | VARCHAR2(1) | Indica a utiliza controle biometrico. | OPERACIONAL | — |
| FIID | VARCHAR2(50) | Identificação da rotina no FLUIG Identity | OPERACIONAL | — |
| VERSAOEXEANT | VARCHAR2(20) | Versão anterior da rotina. | OPERACIONAL | — |
| VERSAOEXEATUAL | VARCHAR2(20) | Versão atual da rotina | OPERACIONAL | — |
| HASHCODEMD5 | VARCHAR2(32) | Hashcode MD5 gerado na atualização da rotina. | OPERACIONAL | — |
| ROTINAWEB | VARCHAR2(1) | Define se a rotina será web ou será aberta no menu desktop | OPERACIONAL | — |
| ROTINA | VARCHAR2(45) | Nome da rotina sem extensão que está sendo executado | OPERACIONAL | — |
| DATASINCRONIZACAO | DATE | Data e hora da sincronização com a central de controle | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(150) | Descrição da rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
