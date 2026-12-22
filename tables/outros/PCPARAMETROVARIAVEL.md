# 📊 Tabela: PCPARAMETROVARIAVEL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código identificador | CHAVE PRIMÁRIA (PK) | — |
| CODPOSICAO | NUMBER(10,0) | Código da variavel no boleto | OPERACIONAL | — |
| CODVARIAVEL | NUMBER(10,0) | Código da variável | CHAVE ESTRANGEIRA (FK) | [PCVARIAVELBOLETO](../financeiro/PCVARIAVELBOLETO.md) |
| NOME | VARCHAR2(50) | Nome do parametro | OPERACIONAL | — |
| FORMULA | CLOB | Valor do parâmetro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
