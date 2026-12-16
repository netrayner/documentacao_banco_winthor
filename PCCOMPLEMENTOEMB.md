# 📊 Tabela: PCCOMPLEMENTOEMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPROD | NUMBER(8,0) | Código do produto | OPERACIONAL | — |
| CODCOMP | NUMBER(8,0) | Código do complemento | OPERACIONAL | — |
| CODEPTO | NUMBER(8,0) | Código do departamento | OPERACIONAL | — |
| CODSEC | NUMBER(8,0) | Código da seção | OPERACIONAL | — |
| CODCATEGORIA | NUMBER(8,0) | Código da categoria | OPERACIONAL | — |
| CODSUBCATEGORIA | NUMBER(8,0) | Código da subcategoria | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código da embalagem | OPERACIONAL | — |
| COMPLEMENTO | VARCHAR2(25) | Complemento a ser inserido | OPERACIONAL | — |
| ACRESCIMO | NUMBER(6,2) | Acréscimo  inserido por complemento | OPERACIONAL | — |
| STATUSCOMP | VARCHAR2(2) | Status do complemento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
