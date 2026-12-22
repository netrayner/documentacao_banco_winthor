# 📊 Tabela: PCLFREGE115

> **Descrição (Oracle):** Tabela de valores de ajustes adicionais para o SPED.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODREG | NUMBER(10,0) | Código do Registro. | CHAVE PRIMÁRIA (PK) | — |
| CODREGAJUSTE | VARCHAR2(8) | Código da informação adicional de ajuste. | OPERACIONAL | — |
| VALORAJUSTE | NUMBER(16,2) | Valor referente à informação adicional de ajuste. | OPERACIONAL | — |
| DESCCOMPLAJUSTE | VARCHAR2(200) | Descrição complementar do ajuste. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da Filial. | OPERACIONAL | — |
| DATAINI | DATE | Data Inicial. | OPERACIONAL | — |
| DATAFIM | DATE | Data Final. | OPERACIONAL | — |
| ORIGEMAJUSTE | VARCHAR2(10) | Origem ajuste E115 | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
