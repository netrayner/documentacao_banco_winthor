# 📊 Tabela: PCDIASUTEIS

> **Descrição (Oracle):** Tabela de ficha de avaliação do fornecedor - Perguntas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Indica a data afim de saber se ela é dia útil. | CHAVE PRIMÁRIA (PK) | — |
| DIAFINANCEIRO | VARCHAR2(1) | Campo para indicar se é um dia útil financeiro SIM ou NÃO. | OPERACIONAL | — |
| DIAVENDAS | VARCHAR2(1) | Campo para indicar se é um dia útil vendas SIM ou NÃO. | OPERACIONAL | — |
| NUMREGIAO | NUMBER(4,0) | Numero da região dos dias uteis | OPERACIONAL | — |
| DIAROTA | VARCHAR2(1) | Campo para indicar se é um dia útil rota SIM ou NÃO. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
