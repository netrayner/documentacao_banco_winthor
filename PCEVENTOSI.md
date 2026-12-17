# 📊 Tabela: PCEVENTOSI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_EVENTO | NUMBER(10,0) | ID do Evento PCEVENTOSC | CHAVE PRIMÁRIA (PK) | — |
| SEQ | NUMBER(10,0) | Sequencia do evento | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAOITEM | VARCHAR2(100) | Descrição do item do Evento | OPERACIONAL | — |
| TABELA | VARCHAR2(30) | Tabela referencia usada nos campos CODIGOREG/SEQREG | OPERACIONAL | — |
| COLUNA | VARCHAR2(30) | Código de referencia usada nos campos CODIGOREG/SEQREG | OPERACIONAL | — |
| SEQREG | VARCHAR2(20) | Sequência de referência do registro | OPERACIONAL | — |
| VALORALFA | VARCHAR2(2000) | Valor alfanumérico | OPERACIONAL | — |
| VALORALFAANT | VARCHAR2(2000) | Valor alfanumérico anterior | OPERACIONAL | — |
| VALORNUM | NUMBER(23,8) | Valor numérico | OPERACIONAL | — |
| VALORNUMANT | NUMBER(23,8) | Valor numérico anterior | OPERACIONAL | — |
| VALORDATE | DATE | Valor data | OPERACIONAL | — |
| VALORDATEANT | DATE | Valor data Anterior | OPERACIONAL | — |
| CODIGOREG | NUMBER(10,0) | Código Registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
