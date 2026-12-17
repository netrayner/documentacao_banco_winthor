# 📊 Tabela: PCLOGBENSPATRIMONIAIS

> **Descrição (Oracle):** Tabela de Log de alterações em Bens Patrimoniais

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| COLUNA | VARCHAR2(30) | Nome da coluna alterada | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(1) | Tipo de dados da coluna | OPERACIONAL | — |
| VALORNUM | NUMBER(28,8) | Valor numérico novo | OPERACIONAL | — |
| VALORNUMANT | NUMBER(28,8) | Valor numérico anterior | OPERACIONAL | — |
| VALORALFA | VARCHAR2(1500) | Valor alfanumérico novo | OPERACIONAL | — |
| VALORALFAANT | VARCHAR2(1500) | Valor alfanumérico anterior | OPERACIONAL | — |
| CODFUNC | NUMBER(8,0) | Matrícula do usuário que alterou o campo | OPERACIONAL | — |
| DATA | DATE | Data da alteração | OPERACIONAL | — |
| OBSERVACOES | VARCHAR2(100) | Observações gerais | OPERACIONAL | — |
| MAQUINA | VARCHAR2(64) | Estação de trabalho utilizada | OPERACIONAL | — |
| PROGRAMA | VARCHAR2(64) | Programa utilizado | OPERACIONAL | — |
| TERMINAL | VARCHAR2(30) | Terminal da rede | OPERACIONAL | — |
| OSUSER | VARCHAR2(30) | Usuário no Sistema Operacional | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
