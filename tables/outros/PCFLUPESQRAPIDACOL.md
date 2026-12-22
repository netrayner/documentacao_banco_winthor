# 📊 Tabela: PCFLUPESQRAPIDACOL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODPESQRAPIDA | VARCHAR2(25) | Código da pesquisa | CHAVE PRIMÁRIA (PK) | [PCFLUPESQRAPIDA](PCFLUPESQRAPIDA.md) |
| NOME | VARCHAR2(130) | Nome da coluna | CHAVE PRIMÁRIA (PK) | — |
| LABEL | VARCHAR2(130) | Tag/classificador para a coluna | OPERACIONAL | — |
| ALINHAMENTO | VARCHAR2(7) | Tipo de alinhamento na tela | OPERACIONAL | — |
| ORDENAVEL | VARCHAR2(5) | Indica se o campo pode ser usado para ordenação | OPERACIONAL | — |
| ESCONDIDO | VARCHAR2(5) | Indica se o campo é invisível | OPERACIONAL | — |
| COMPRIMENTO_MEDIO | NUMBER(5,0) | Comprimento para slots de tamanho médio | OPERACIONAL | — |
| COMPRIMENTO_PEQUENO | NUMBER(5,0) | Comprimento para slots de tamanho pequeno | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
