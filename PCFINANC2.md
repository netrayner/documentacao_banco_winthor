# 📊 Tabela: PCFINANC2

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| TIPODADO | VARCHAR2(10) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODIGON | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODIGOA | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(24,8) | Sem descrição | OPERACIONAL | — |
| DTGERACAO | DATE | Sem descrição | OPERACIONAL | — |
| CODROTINA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Sem descrição | OPERACIONAL | — |
| VALOR2 | NUMBER(24,8) | Sem descrição | OPERACIONAL | — |
| LISTAFILIAISBANCOCAIXA | VARCHAR2(4000) | Lista das filiais vinculadas ao caixa / banco cadastradas na rotiina 524 | OPERACIONAL | — |
| PARMULTIFILIALCAIXABANCO3882 | VARCHAR2(1) | Status do parametro 3882 multifiliais caixa/banco. | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
