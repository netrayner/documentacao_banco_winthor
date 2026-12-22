# 📊 Tabela: PCLOGCONFERENCIAFRETE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAREGISTRO | DATE | Data em que foi executada a alteração | OPERACIONAL | — |
| CODUSUARIO | NUMBER(8,0) | Código do usuário responsável pela alteração | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Motivo da alteração | OPERACIONAL | — |
| CTE | NUMBER(10,0) | Número do CTe vinculado ou com financeiro gerado | OPERACIONAL | — |
| VINCULADO | VARCHAR2(1) | Quando o valor for "S" indica que foi uma vinculação, "N" que foi uma validação | OPERACIONAL | — |
| FINANCEIRO | VARCHAR2(1) | Quando o valor for "S" indica que é um log de geração de financeiro | OPERACIONAL | — |
| VALORANTERIOR | VARCHAR2(10) | Valor antes da alteração | OPERACIONAL | — |
| ROTINALANC | VARCHAR2(6) | Rotina responsável pelo registro | OPERACIONAL | — |
| APLICACAO | VARCHAR2(40) | Aplicação utilizada para fazer o registro | OPERACIONAL | — |
| TERMINAL | VARCHAR2(40) | Terminal utilizado pra o fazer o registro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
