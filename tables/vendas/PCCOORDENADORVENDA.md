# 📊 Tabela: PCCOORDENADORVENDA

> **Descrição (Oracle):** tabela para armazenar informações sobre os coordenadores de venda.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Indica o código do coordenador de venda. | OPERACIONAL | — |
| PERCOM | NUMBER(8,4) | Indica o percentual de comissão. | OPERACIONAL | — |
| NOME | VARCHAR2(60) | Indica o nome coordenador. | OPERACIONAL | — |
| CODGERENTE | NUMBER(4,0) | Indica o código do gerente do coordenador. | OPERACIONAL | — |
| CODUSUR | NUMBER(4,0) | Código do RCA | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
