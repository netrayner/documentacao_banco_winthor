# 📊 Tabela: PCREINFR2040I

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2040C_ID | NUMBER(8,0) | Identificador registro 2040 cabeçalho | OPERACIONAL | — |
| RECNUM | NUMBER(22,0) | RecNum da tabela PCLANC | OPERACIONAL | — |
| TIPOREPASSE | NUMBER(8,0) | Tipo do repasse | OPERACIONAL | — |
| VLBRUTOREPASSE | NUMBER(12,2) | Valor bruto do repasse | OPERACIONAL | — |
| VLRETENCAO | NUMBER(12,2) | Valor de retenção | OPERACIONAL | — |
| DESCRRECURSO | VARCHAR2(300) | Descrição do recurso | OPERACIONAL | — |
| STATUS | VARCHAR2(100) | Status | OPERACIONAL | — |
| RETEMVALOR | VARCHAR2(1) | Retem valor | OPERACIONAL | — |
| RETIFICACAO | VARCHAR2(1) | Controle de processo em retificação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
