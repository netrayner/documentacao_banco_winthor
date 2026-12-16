# 📊 Tabela: PCLAYOUTBOLETO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código identificador | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(50) | Nome do layout | OPERACIONAL | — |
| TAMANHO | NUMBER(4,0) | Tamanho do Layout | OPERACIONAL | — |
| BANCOCORRESPONDENTE | NUMBER(10,0) | Variavel de banco correspondente | OPERACIONAL | — |
| VARIAVELLINHADIGITAVEL | NUMBER(10,0) | Variavel de linha digitável | OPERACIONAL | — |
| STATUS | VARCHAR2(15) | Status da variável, Invalido ou válido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
