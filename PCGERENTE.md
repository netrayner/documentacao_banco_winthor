# 📊 Tabela: PCGERENTE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGERENTE | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOMEGERENTE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| VLCORRENTE | NUMBER(22,6) | Valor do conta corrente | OPERACIONAL | — |
| VLLIMCRED | NUMBER(22,6) | Valor do limite do crédito | OPERACIONAL | — |
| USADEBCRED | VARCHAR2(1) | Usa débito e crédito | OPERACIONAL | — |
| COD_CADRCA | NUMBER(4,0) | Código de RCA que representa o gerente | OPERACIONAL | — |
| CPF | VARCHAR2(20) | CPF do Gerente | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | email do Gerente | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de Gerente | OPERACIONAL | — |
| CODGERENTESUPERIOR | NUMBER(4,0) | Código do Gerente Superior | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
