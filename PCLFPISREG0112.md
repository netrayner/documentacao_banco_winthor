# 📊 Tabela: PCLFPISREG0112

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | CHAVE PRIMÁRIA (PK) | — |
| DATAINI | DATE | Data Inicial do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| DATAFIM | DATE | Data Final do Período Selecionado. | CHAVE PRIMÁRIA (PK) | — |
| INDST | NUMBER(1,0) | Indicador de Situação Tributária. | OPERACIONAL | — |
| PERRECBRUTRIBMI | NUMBER(15,6) | Percentual do Rateio da Receita Bruta Não-Cumulativa - Tributada no Mercado Interno. | OPERACIONAL | — |
| PERRECBRUNTMI | NUMBER(15,6) | Percentual do Rateio da Receita Bruta Não-Cumulativa ¿ Não Tributada no Mercado Interno. | OPERACIONAL | — |
| PERRECBRUEXP | NUMBER(15,6) | Percentual do Rateio da Receita Bruta Não Cumulativa - Exportação. | OPERACIONAL | — |
| PERRECBRUCUM | NUMBER(15,6) | Percentual do Rateio da Receita Bruta Cumulativa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
