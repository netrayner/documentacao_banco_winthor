# 📊 Tabela: PCREINFR2030I

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2030C_ID | NUMBER(8,0) | Identificador do registro 2030 cabeçalho | OPERACIONAL | — |
| RECNUM | NUMBER(22,0) | RecNum da tabela PCLANC | OPERACIONAL | — |
| TIPOREPASSE | NUMBER(8,0) | Tipo de repasse | OPERACIONAL | — |
| VLBRUTOREPASSE | NUMBER(12,2) | Valor bruto do repasse | OPERACIONAL | — |
| VLRETENCAO | NUMBER(12,2) | Valor de retenção | OPERACIONAL | — |
| DESCRRECURSO | VARCHAR2(300) | Descrição do recurso | OPERACIONAL | — |
| STATUS | VARCHAR2(100) | Status | OPERACIONAL | — |
| RETEMVALOR | VARCHAR2(1) | Retem valor | OPERACIONAL | — |
| RETIFICACAO | VARCHAR2(1) | Controle de processo em retificação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
