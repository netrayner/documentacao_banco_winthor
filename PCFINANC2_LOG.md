# 📊 Tabela: PCFINANC2_LOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ROTINA | VARCHAR2(256) | Rotina que fez update/delete na pcfinanc2 | OPERACIONAL | — |
| TERMINAL | VARCHAR2(256) | máquina onde foi feito o update/delete | OPERACIONAL | — |
| OS_USER | VARCHAR2(256) | usuário que fez o update/delete | OPERACIONAL | — |
| DATA_GRAVACAO | DATE | data/hora do update/delete | OPERACIONAL | — |
| OPERACAO | VARCHAR2(20) | se é UPDATE/DELETE | OPERACIONAL | — |
| TIPOINFO | VARCHAR2(10) | se é OLD/NEW (update grava duas vezes) | OPERACIONAL | — |
| DATA | DATE | backup do campo da pcfinanc2 | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| TIPODADO | VARCHAR2(10) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| CODIGON | NUMBER(10,0) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| CODIGOA | VARCHAR2(4) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| VALOR | NUMBER(20,6) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| DTGERACAO | DATE | backup do campo da pcfinanc2 | OPERACIONAL | — |
| CODROTINA | NUMBER(4,0) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | backup do campo da pcfinanc2 | OPERACIONAL | — |
| VALOR2 | NUMBER(18,6) | backup do campo da pcfinanc2 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
