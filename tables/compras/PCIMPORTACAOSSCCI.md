# 📊 Tabela: PCIMPORTACAOSSCCI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID_GRUPO_CAIXA | VARCHAR2(14) | ID do grupo de caixa importado | OPERACIONAL | — |
| EAN_PRODUTO | VARCHAR2(20) | Ean do produto importado | OPERACIONAL | — |
| QT_PROD_CAIXA | NUMBER(10,0) | Quantidade do produto em cada caixa | OPERACIONAL | — |
| QT_CONF | NUMBER(10,0) | Quantidade conferida de cada produto importado | OPERACIONAL | — |
| CODCONF | NUMBER(4,0) | Código do usuário que realizou a conferência | OPERACIONAL | — |
| DATA_CONF | DATE | Data em que foi realizada a conferência do item | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto importado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
