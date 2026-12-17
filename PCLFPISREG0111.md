# 📊 Tabela: PCLFPISREG0111

> **Descrição (Oracle):** RECEITA BRUTA MENSAL PARA FINS DE RATEIO DE CRÉDITOS COMUNS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| DATAINI | DATE | Data Inicial do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| DATAFIM | DATE | Data Final do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| RECBRUNCUMTRIBMI | NUMBER(15,6) | Receita Bruta não Cumulativa Tributada no Mercado Interno. | OPERACIONAL | — |
| RECBRUNCUMNTMI | NUMBER(15,6) | Receita Bruta Não-Cumulativa ¿ Não Tributada no Mercado Interno. | OPERACIONAL | — |
| RECBRUNCUMEXP | NUMBER(15,6) | Receita Bruta Não-Cumulativa - Exportação. | OPERACIONAL | — |
| RECBRUCUM | NUMBER(15,6) | Receita Bruta Cumulativa. | OPERACIONAL | — |
| RECBRUTOTAL | NUMBER(15,6) | Receita Bruta Total. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
