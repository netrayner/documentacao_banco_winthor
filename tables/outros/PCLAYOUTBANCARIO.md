# 📊 Tabela: PCLAYOUTBANCARIO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Codigo do layout bancario | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(100) | Nome Layout | OPERACIONAL | — |
| TAMANHO | NUMBER(10,0) | Tamanho Layout | OPERACIONAL | — |
| TIPO | VARCHAR2(10) | Tipo Layout | OPERACIONAL | — |
| FINALIDADE | VARCHAR2(20) | Finalidade Layout | OPERACIONAL | — |
| STATUS | VARCHAR2(15) | Status layout | OPERACIONAL | — |
| CODIGO_ESTRUTURA | NUMBER(10,0) | Codigo Estrututra | CHAVE ESTRANGEIRA (FK) | [PCESTRUTURALAYOUT](../fiscal/PCESTRUTURALAYOUT.md) |
| CONFIGURACOES | CLOB | Configuraçãoes Layout | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
