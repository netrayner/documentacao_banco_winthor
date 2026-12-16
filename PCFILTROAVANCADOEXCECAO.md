# 📊 Tabela: PCFILTROAVANCADOEXCECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do filtro avançado | OPERACIONAL | — |
| CODCONFIG | NUMBER(4,0) | Código da configuração | OPERACIONAL | — |
| NUMREGRA | NUMBER(2,0) | Número da regra | OPERACIONAL | — |
| OPERADOR | VARCHAR2(15) | Operador da exceção | OPERACIONAL | — |
| VALOR_VARCHAR | VARCHAR2(100) | Valor varchar | OPERACIONAL | — |
| INICIAL_NUMBER | NUMBER(10,2) | Inicial number | OPERACIONAL | — |
| FINAL_NUMBER | NUMBER(10,2) | Final number | OPERACIONAL | — |
| INICIAL_DATE | DATE | Inicial date | OPERACIONAL | — |
| FINAL_DATE | DATE | Final date | OPERACIONAL | — |
| DATA_CORRENTE | VARCHAR2(1) | Data corrente | OPERACIONAL | — |
| NUMCRITERIO | NUMBER(2,0) | Número do Critério | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
