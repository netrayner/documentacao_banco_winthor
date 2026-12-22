# 📊 Tabela: PCVARIAVELBOLETO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código identificador | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(50) | Nome da variável | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(255) | Descrição da variável | OPERACIONAL | — |
| TIPOVARIAVEL | VARCHAR2(15) | Tipo de variável | OPERACIONAL | — |
| TIPODADOS | VARCHAR2(15) | Tipo do retorno da variável | OPERACIONAL | — |
| TIPOCONTEUDO | VARCHAR2(15) | Tipo de conteúdo da variável | OPERACIONAL | — |
| VARIAVELNOSSONUMERO | VARCHAR2(15) | Tipo da variavel de nosso número | OPERACIONAL | — |
| CONTEUDO | CLOB | Conteúdo | OPERACIONAL | — |
| STATUS | VARCHAR2(15) | Status invalido ou válido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
