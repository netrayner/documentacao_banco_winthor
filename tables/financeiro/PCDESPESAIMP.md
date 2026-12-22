# 📊 Tabela: PCDESPESAIMP

> **Descrição (Oracle):** Tabela de Despesas de Importação.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODDESPESA | NUMBER(10,0) | Código da Despesa de Importação. | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(40) | Descrição da Despesa de Importação. | OPERACIONAL | — |
| CODSISCOMEX | NUMBER(10,0) | Código SISCOMEX da Despesa de Importação. | OPERACIONAL | — |
| TIPODESPESA | NUMBER(3,0) | Tipo da Despesa de Importação. | OPERACIONAL | — |
| TIPORATEIO | NUMBER(3,0) | Forma de Proporcionalizaç ão do custo da Despesa de Importação | OPERACIONAL | — |
| CODCONTA | NUMBER(10,0) | Código da Conta Gerencial da Despesa de Importação. | OPERACIONAL | — |
| VALOR | NUMBER(12,6) | Valor fixo da despesa de importação. | OPERACIONAL | — |
| PERCVALOR | NUMBER(12,6) | Percentual fixo para definir o valor da despesa | OPERACIONAL | — |
| GERACP | VARCHAR2(1) | Informa se a despesa deve gerar contas a pagar | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
