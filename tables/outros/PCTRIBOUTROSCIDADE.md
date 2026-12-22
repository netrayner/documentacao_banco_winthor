# 📊 Tabela: PCTRIBOUTROSCIDADE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Código da filial para vínculo com a PCTRIBOUTROS | OPERACIONAL | — |
| UF | VARCHAR2(2) | Estado, para vínculo com a PCTRIBOUTROS | OPERACIONAL | — |
| PERCISS | NUMBER(4,2) | Percentual de ISS por cidade IBGE | OPERACIONAL | — |
| CODCIDADEIBGE | NUMBER(10,0) | Código da cidade IBGE | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
