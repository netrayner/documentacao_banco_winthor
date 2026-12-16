# 📊 Tabela: PCLOGPARAMLOGISTICA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ROTINA | VARCHAR2(30) | Rotina a que se refere o parâmetro. | OPERACIONAL | — |
| DATA | DATE | Data de utilização do parâmetro. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Transação de saída | OPERACIONAL | — |
| NUMTRANSENT | NUMBER(10,0) | Transação de entrada | OPERACIONAL | — |
| PARAMETRO | VARCHAR2(100) | Nome do parâmetro | OPERACIONAL | — |
| VALOR | VARCHAR2(100) | Valor do parâmetro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
