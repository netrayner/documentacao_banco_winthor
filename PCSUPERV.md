# 📊 Tabela: PCSUPERV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSUPERVISOR | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| REGIONAL | NUMBER(2,0) | Sem descrição | OPERACIONAL | — |
| COD_CADRCA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCPARTVENDAPREV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| PERCMARGEMPREV | NUMBER(8,4) | Sem descrição | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| TIPOSUPERVISOR | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| PERCOMISSAO | NUMBER(4,2) | Sem descrição | OPERACIONAL | — |
| DTADMISSAO | DATE | Sem descrição | OPERACIONAL | — |
| DTDEMISSAO | DATE | Indica a data de emissão. | OPERACIONAL | — |
| CPF | VARCHAR2(20) | Indica o numero do CPF. | OPERACIONAL | — |
| CODCOORDENADOR | NUMBER(10,0) | Indica o Coordenador de venda. | OPERACIONAL | — |
| EMAIL | VARCHAR2(100) | Email do supervisor | OPERACIONAL | — |
| VLCORRENTE | NUMBER(22,6) | Valor do conta corrente | OPERACIONAL | — |
| VLLIMCRED | NUMBER(22,6) | Valor do limite do crédito | OPERACIONAL | — |
| USADEBCRED | VARCHAR2(1) | Usa débito e crédito | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
