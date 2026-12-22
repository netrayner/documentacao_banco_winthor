# 📊 Tabela: PCRESTRICAOAVANCADAEXCECAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da restrição avançada | OPERACIONAL | — |
| CODCONFIG | NUMBER(4,0) | Código da configuração da restrição avançada | OPERACIONAL | — |
| NUMREGRA | NUMBER(2,0) | Número da regra | OPERACIONAL | — |
| OPERADOR | VARCHAR2(15) | Operador da exceção | OPERACIONAL | — |
| VALOR_VARCHAR | VARCHAR2(100) | Valor em alfanumérico da exceção | OPERACIONAL | — |
| INICIAL_NUMBER | NUMBER(10,2) | Valor inicial em numérico da exceção | OPERACIONAL | — |
| FINAL_NUMBER | NUMBER(10,2) | Valor final em numérico da exceção | OPERACIONAL | — |
| INICIAL_DATE | DATE | Valor inicial em data da restrição | OPERACIONAL | — |
| FINAL_DATE | DATE | Valor final em data da exceção | OPERACIONAL | — |
| DATA_CORRENTE | VARCHAR2(1) | Usa a data corrente | OPERACIONAL | — |
| NUMCRITERIO | NUMBER(2,0) | Número do Critério | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
