# 📊 Tabela: PCCOMPLEMENTOORCAI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMORCA | NUMBER(10,0) | Número do Orçamento | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQITEMORCA | NUMBER(20,0) | Número de sequência do item | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(10,0) | Número de sequência do complemento | CHAVE PRIMÁRIA (PK) | — |
| CODCOMP | NUMBER(8,0) | Código do complemento | OPERACIONAL | — |
| CODAUXILIAR | NUMBER(20,0) | Código Auxiliar | OPERACIONAL | — |
| QTCOMP | NUMBER(20,6) | Quantidade de complementos | OPERACIONAL | — |
| VLACRESCIMO | NUMBER(8,2) | Valor do acréscimo | OPERACIONAL | — |
| TOTALACRESCIMO | NUMBER(12,2) | Valor total do acréscimo | OPERACIONAL | — |
| IMPRIMERESTAURANTE | VARCHAR2(1) | Imprime complemento no restaurante. | OPERACIONAL | — |
| IMPRESSORESTAURANTE | VARCHAR2(1) | STATUS DE IMPRESSAO | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
