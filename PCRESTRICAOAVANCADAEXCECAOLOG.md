# 📊 Tabela: PCRESTRICAOAVANCADAEXCECAOLOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código da restrição | OPERACIONAL | — |
| CODCONFIG | NUMBER(4,0) | Código de configuração do campo | OPERACIONAL | — |
| NUMREGRA | NUMBER(2,0) | Número da regra | OPERACIONAL | — |
| OPERADOR | VARCHAR2(15) | Operador usado para filtragem da restrição | OPERACIONAL | — |
| VALOR_VARCHAR | VARCHAR2(100) | Valor em texto | OPERACIONAL | — |
| INICIAL_NUMBER | NUMBER(10,2) | Valor em númerico ou valor inicial númerico | OPERACIONAL | — |
| FINAL_NUMBER | NUMBER(10,2) | Valor final em numérico | OPERACIONAL | — |
| INICIAL_DATE | DATE | Valor em data ou valor da data inicial | OPERACIONAL | — |
| FINAL_DATE | DATE | Valor da data final | OPERACIONAL | — |
| DATA_CORRENTE | VARCHAR2(1) | Se usa data corrente | OPERACIONAL | — |
| NUMCRITERIO | NUMBER(2,0) | Número do Critério | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
