# 📊 Tabela: PCLOGCAIXA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Sem descrição | OPERACIONAL | — |
| HORA | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| MINUTO | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| NUMCAIXA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNCCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODFISCALCX | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| CODCLI | NUMBER(6,0) | Sem descrição | OPERACIONAL | — |
| VALOR | NUMBER(16,3) | Sem descrição | OPERACIONAL | — |
| HISTORICO | VARCHAR2(400) | Sem descrição | OPERACIONAL | — |
| NUMCUPOM | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| EXPORTADO | VARCHAR2(1) | Flag se a exportação ocorreu. | OPERACIONAL | — |
| DTEXPORTACAO | DATE | Data em que a exportação do BD local ocorreu. | OPERACIONAL | — |
| NUMSEQ | NUMBER(10,0) | Número de Sequência. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| MOTIVOCANCELAMENTO | VARCHAR2(150) | Motivo do cancelamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
