# 📊 Tabela: PCMOVENDPENDCONFLOTELOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATALOG | DATE | Data de registro do log | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Filial da OS | OPERACIONAL | — |
| NUMOS | NUMBER(10,0) | Numero da OS | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Número do lote | OPERACIONAL | — |
| QT | NUMBER(20,8) | Quantidade | OPERACIONAL | — |
| CODOPER | VARCHAR2(2) | Código de operação | OPERACIONAL | — |
| TIPOOS | NUMBER(4,0) | Tipo da OS | OPERACIONAL | — |
| QTPECAS | NUMBER(20,8) | Quantidade de peças | OPERACIONAL | — |
| CODENDERECO | NUMBER(10,0) | Código do endereco | OPERACIONAL | — |
| QTORIG | NUMBER(20,8) | Quantidade Original | OPERACIONAL | — |
| DESDOBRADO | VARCHAR2(1) | Desdobramente | OPERACIONAL | — |
| INDUCAOFINALIZADA | VARCHAR2(1) | Indução finalizada | OPERACIONAL | — |
| DTVAL | DATE | Data de Validade | OPERACIONAL | — |
| CODFILIAL_ANT | VARCHAR2(2) | Código de filial anterior | OPERACIONAL | — |
| NUMOS_ANT | NUMBER(10,0) | Numero anterior da OS | OPERACIONAL | — |
| CODPROD_ANT | NUMBER(6,0) | Produto anterior | OPERACIONAL | — |
| NUMLOTE_ANT | VARCHAR2(15) | Numero do lote anterior | OPERACIONAL | — |
| QT_ANT | NUMBER(20,8) | Quantidade anterior | OPERACIONAL | — |
| CODOPER_ANT | VARCHAR2(2) | Código da Operação anterior | OPERACIONAL | — |
| TIPOOS_ANT | NUMBER(4,0) | Tipo de OS anterior | OPERACIONAL | — |
| QTPECAS_ANT | NUMBER(20,8) | Quantidade de peças anterior | OPERACIONAL | — |
| CODENDERECO_ANT | NUMBER(10,0) | Código do endereço anterior | OPERACIONAL | — |
| QTORIG_ANT | NUMBER(20,8) | Quantidade Original | OPERACIONAL | — |
| DESDOBRADO_ANT | VARCHAR2(1) | Desdobrado | OPERACIONAL | — |
| INDUCAOFINALIZADA_ANT | VARCHAR2(1) | Indução finalizada anterior | OPERACIONAL | — |
| DTVAL_ANT | DATE | Validade anterior | OPERACIONAL | — |
| ACAO | VARCHAR2(20) | Ação realizada | OPERACIONAL | — |
| MACHINE | VARCHAR2(64) | Maquina onde foi realizada | OPERACIONAL | — |
| PROGRAM | VARCHAR2(48) | Programa que executou | OPERACIONAL | — |
| TERMINAL | VARCHAR2(30) | Terminal realizado | OPERACIONAL | — |
| OSUSER | VARCHAR2(30) | Usuário Realizado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
