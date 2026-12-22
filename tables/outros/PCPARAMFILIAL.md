# 📊 Tabela: PCPARAMFILIAL

> **Descrição (Oracle):** Tabela parâmetro de filial.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NOME | VARCHAR2(34) | Nome do parâmetro. | CHAVE PRIMÁRIA (PK) | [PCMETAPARAMFILIAL](../vendas/PCMETAPARAMFILIAL.md) |
| CODFILIAL | VARCHAR2(2) | Código da filial que o parâmetro está relacionado. Use 999 para valores por empresa, e não por filial. | CHAVE PRIMÁRIA (PK) | — |
| VALOR | VARCHAR2(1000) | Valor do parâmetros. O valor do parâmetro deve ser convertido para varchar2 antes de salvar. | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
