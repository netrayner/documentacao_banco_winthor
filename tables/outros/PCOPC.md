# 📊 Tabela: PCOPC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| CODPRODMASTER | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| METODO | VARCHAR2(4) | Sem descrição | OPERACIONAL | — |
| QTPRODUZIR | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| QTPRODUZIDA | NUMBER(20,8) | Sem descrição | OPERACIONAL | — |
| DTLANC | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCLANC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTCANCEL | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCCANCEL | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTINICIO | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCINICIO | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTFECHA | DATE | Sem descrição | OPERACIONAL | — |
| CODFUNCFECHA | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| QTHORAS | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| DTPREVINICIO | DATE | Sem descrição | OPERACIONAL | — |
| NUMLOTE | VARCHAR2(15) | Sem descrição | OPERACIONAL | — |
| OBS | VARCHAR2(150) | Sem descrição | OPERACIONAL | — |
| CODFUNCAMX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| DTENTAMX | DATE | Sem descrição | OPERACIONAL | — |
| PARECERAMX | VARCHAR2(2) | Sem descrição | OPERACIONAL | — |
| NOMEDOCOP | VARCHAR2(100) | Sem descrição | OPERACIONAL | — |
| NUMPED | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| QTORIGINAL | NUMBER(20,8) | Indica a Quantidade original da ordem de produção. | OPERACIONAL | — |
| FINALIZAPRODUCAO | VARCHAR2(1) | Identificar o término de uma linha de produção. | OPERACIONAL | — |
| REPROCESSO | VARCHAR2(1) | Informa se a op é de reprocesso ou não. | OPERACIONAL | — |
| NUMOPCENTRAL | NUMBER(8,0) | Número da ordem de produção centralizada. | OPERACIONAL | — |
| QTDIAS | NUMBER(6,0) | Armazena o tempo médio de produção de uma OP | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
