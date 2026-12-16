# 📊 Tabela: PCPLANOCONTASPEDECF

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPLANOCONTA_SPED | NUMBER(7,0) | Indica o código do plano contas SPED. | OPERACIONAL | — |
| CODCONTA_SPED | VARCHAR2(20) | Indica o código da conta SPED. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(200) | Indica a descrição da conta. | OPERACIONAL | — |
| ORIENTACOES | VARCHAR2(1000) | Indica a especificação sobre a utilizaade da conta. | OPERACIONAL | — |
| DTINICIO | DATE | Data inicial. | OPERACIONAL | — |
| DTFIM | DATE | Data final | OPERACIONAL | — |
| ORDEM | VARCHAR2(5) | Ordem da conta no grupo | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo da conta: Analítica (A) ou Sintética (S) | OPERACIONAL | — |
| COD_SUP | VARCHAR2(20) | Código da conta superior | OPERACIONAL | — |
| NIVEL | VARCHAR2(2) | Nível da conta | OPERACIONAL | — |
| NATUREZA | VARCHAR2(5) | Indica o grupo ao qual a conta pertence | OPERACIONAL | — |
| TIPOPLANOCONTAREF | VARCHAR2(2) | Indica o tipo do plano de contas | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
