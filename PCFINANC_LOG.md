# 📊 Tabela: PCFINANC_LOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ROTINA | VARCHAR2(256) | Rotina que deu o update/delete | OPERACIONAL | — |
| TERMINAL | VARCHAR2(256) | máquina deu o update/delete | OPERACIONAL | — |
| OS_USER | VARCHAR2(256) | usuário que deu o update/delete | OPERACIONAL | — |
| DATA_GRAVACAO | DATE | hora do update/delete | OPERACIONAL | — |
| OPERACAO | VARCHAR2(20) | se é DELETE ou UPDATE | OPERACIONAL | — |
| TIPOINFO | VARCHAR2(10) | se é OLD/NEW(update grava duas vezes) | OPERACIONAL | — |
| DATA | DATE | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOBCO | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOLP | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCR | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOESTFIN | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOESTREAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCP | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOREAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOFIN | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| VENDAREAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| RECEBREAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| CMVREAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCHDV | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDODIN | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOAPLI | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| RECEBREAL2 | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| RECEBREAL3 | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| RECEBREAL4 | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| AUXTMP | NUMBER(6,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| VLVENDAPREV | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| MARGEMPREV | NUMBER(8,4) | backup do campo da PCFINANC | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | backup do campo da PCFINANC | OPERACIONAL | — |
| DTGERACAO | DATE | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCX | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOVALE | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOEMPRESTATIVO | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOEMPRESTPASSIVO | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCTRANS | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCRFOR | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOINVESTATIVO | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOINVESTPASSIVO | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOADIANTFOR | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCREDCLI | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOTITULOVENDOR | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| CODROTINA | NUMBER(4,0) | backup do campo da PCFINANC | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCPMANUAL | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOREAL2 | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOESTCONSIGVEND | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |
| SALDOCPOUTROS | NUMBER(16,2) | backup do campo da PCFINANC | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
