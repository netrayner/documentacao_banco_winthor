# 📊 Tabela: PCLOGESTCR

> **Descrição (Oracle):** Log para rastreamento de movimentação da tabela PCESTCR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PROGRAMA | VARCHAR2(80) | Nome do programa que realizou a movimentação. | OPERACIONAL | — |
| DATALOG | DATE | Data da movimentação com hora. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Codigo da cobrança movimentada. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Codigo do banco movimentado. | OPERACIONAL | — |
| VALOR | NUMBER(16,2) | Valor Final do saldo banco. | OPERACIONAL | — |
| VALOR_OLD | NUMBER(16,2) | Valor inicial do saldo banco. | OPERACIONAL | — |
| VALORCONCILIADO | NUMBER(16,2) | Valor final do saldo conciliado. | OPERACIONAL | — |
| VALORCONCILIADO_OLD | NUMBER(16,2) | Valor inicial do saldo conciliado. | OPERACIONAL | — |
| MAQUINA | VARCHAR2(80) | Nome da maquina que executou a movimentação. | OPERACIONAL | — |
| USUARIO | VARCHAR2(80) | Nome do Usuario que executou a movimentação. | OPERACIONAL | — |
| DIF | NUMBER(16,4) | Diferença do saldo inicial e final do saldo do banco. | OPERACIONAL | — |
| DIFCONCIL | NUMBER(16,4) | diferença do saldo inicial e final do saldo conciliado do banco. | OPERACIONAL | — |
| OK | VARCHAR2(1) | verificação se o processo foi correto. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
