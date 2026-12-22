# 📊 Tabela: PCLOGCOMISSAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data do Fechamento | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Código do Funcionário | OPERACIONAL | — |
| CODROTINA | NUMBER(6,0) | Código da Rotina | OPERACIONAL | — |
| PERIODO | VARCHAR2(30) | Período de fechamento | OPERACIONAL | — |
| CODSUPERV | VARCHAR2(30) | Código do Supervisor | OPERACIONAL | — |
| CODRCA | VARCHAR2(30) | Código do RCA | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(100) | Observações | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Descrição do Programa | OPERACIONAL | — |
| CALCCOMISSAOITEMVENDA | VARCHAR2(1) | Comissão calculada nos itens | OPERACIONAL | — |
| CALCCOMISSAORATEADA | VARCHAR2(1) | Comissão reateada RCA / Operador | OPERACIONAL | — |
| DATAINICIO | DATE | Início do Período de apuração | OPERACIONAL | — |
| DATAFIM | DATE | Final do Período de apuração | OPERACIONAL | — |
| VERSAOROTINA | VARCHAR2(30) | Versão da Rotina | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
