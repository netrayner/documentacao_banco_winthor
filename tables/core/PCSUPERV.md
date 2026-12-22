# 📊 Tabela: PCSUPERV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODSUPERVISOR | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Nome | OPERACIONAL | — |
| REGIONAL | NUMBER(2,0) | Regional | OPERACIONAL | — |
| COD_CADRCA | NUMBER(4,0) | RCA | OPERACIONAL | — |
| POSICAO | VARCHAR2(1) | Posicao | OPERACIONAL | — |
| PERCPARTVENDAPREV | NUMBER(8,4) | % de venda prevista | OPERACIONAL | — |
| PERCMARGEMPREV | NUMBER(8,4) | % de margem prevista | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Código do gerente | OPERACIONAL | — |
| TIPOSUPERVISOR | VARCHAR2(1) | Tipo de supervisor | OPERACIONAL | — |
| PERCOMISSAO | NUMBER(4,2) | % de comissão | OPERACIONAL | — |
| DTADMISSAO | DATE | Data de admissão | OPERACIONAL | — |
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
