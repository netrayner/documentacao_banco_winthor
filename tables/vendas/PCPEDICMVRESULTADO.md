# 📊 Tabela: PCPEDICMVRESULTADO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMPED | NUMBER(10,0) | Número do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODPROD | NUMBER(6,0) | Código do produto | CHAVE PRIMÁRIA (PK) | — |
| NUMSEQ | NUMBER(20,0) | Número de sequência do item dentro do pedido | CHAVE PRIMÁRIA (PK) | — |
| CODFORMULA | VARCHAR2(200) | Código da fórmula utilizado | CHAVE PRIMÁRIA (PK) | — |
| REGISTRO | VARCHAR2(100) | Código do atributo retornado, podendo ser um sub-formula | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(22,6) | Valor retornado | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
