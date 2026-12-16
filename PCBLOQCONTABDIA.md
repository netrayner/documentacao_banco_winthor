# 📊 Tabela: PCBLOQCONTABDIA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial | OPERACIONAL | — |
| ANO | NUMBER(4,0) | Ano do bloqueio | OPERACIONAL | — |
| MES | NUMBER(2,0) | Mês do bloqueio | OPERACIONAL | — |
| DIA | NUMBER(2,0) | Dia do bloqueio | OPERACIONAL | — |
| BLOQUEADO | VARCHAR2(1) | Indica se está bloqueado | OPERACIONAL | — |
| CODCONFEXERCICIO | NUMBER(8,0) | Código do exercício. | OPERACIONAL | — |
| ROTINABLOQUEIO | NUMBER(4,0) | Código rotina bloqueio | OPERACIONAL | — |
| BLOQUEADO_CONTADOR | VARCHAR2(1) | Coluna referente ao bloqueio realizado pelo processo de Perfil Contador | OPERACIONAL | — |
| BLOQUEIOPERFILCONTADOR | VARCHAR2(1) | Indica se o dia está bloqueio para o perfil de contador da empresa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
