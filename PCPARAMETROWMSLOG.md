# 📊 Tabela: PCPARAMETROWMSLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(40) | nome do parâmetro alterado | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | codigo da filial do parametro | OPERACIONAL | — |
| VALORANT | VARCHAR2(100) | Valor antes da alteracao | OPERACIONAL | — |
| VALOR | VARCHAR2(100) | Valor depois da alteracao | OPERACIONAL | — |
| VALORUTILIZADO | VARCHAR2(100) | Valor considerado pela rotina | OPERACIONAL | — |
| CODROTINA | VARCHAR2(30) | Codigo da rotina que gravou o log | OPERACIONAL | — |
| USUARIO | NUMBER(8,0) | Codigo do usuario que utilizou a rotina | OPERACIONAL | — |
| DATA | DATE | Data de inserção do log | OPERACIONAL | — |
| LOGS | VARCHAR2(1000) | Campo para colocar logs necessários de cada rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
