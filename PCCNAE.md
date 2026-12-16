# 📊 Tabela: PCCNAE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCNAE | VARCHAR2(60) | Código Nacional Atividade Econômica. | CHAVE PRIMÁRIA (PK) | — |
| DESCCNAE | VARCHAR2(250) | Descrição Nacional Atividade Econômica. | OPERACIONAL | — |
| CODATIV1 | NUMBER(6,0) | Código Atividade. | CHAVE ESTRANGEIRA (FK) | [PCATIVI](PCATIVI.md) |
| PERCARGATRIBMEDIA | NUMBER(8,4) | Percentual de carga tributária média | OPERACIONAL | — |
| MARGEMMVA | NUMBER(8,4) | Margem de lucro | OPERACIONAL | — |
| PERLIMVENDACNAE | NUMBER(18,6) | Percentual de limite de venda por CNAE | OPERACIONAL | — |
| PERCFATMES | NUMBER(18,2) | Percentual sobre o faturamento total | OPERACIONAL | — |
| FATMEDIOMENSAL | NUMBER(18,2) | Valor do faturamento médio mensal | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
