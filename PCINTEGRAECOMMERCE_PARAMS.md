# 📊 Tabela: PCINTEGRAECOMMERCE_PARAMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Identificador da chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| CODIGO | NUMBER(20,0) | Código identificador | OPERACIONAL | — |
| CODLAYOUT | NUMBER(6,0) | Código do layout referente a tabela PCINTEGRAECOMMERCE_LAYOUTI | CHAVE ESTRANGEIRA (FK) | [PCINTEGRAECOMMERCE_LAYOUTC](PCINTEGRAECOMMERCE_LAYOUTC.md) |
| CODFILIAL | VARCHAR2(2) | Código da Filial se null corresponde a filial GERAL | OPERACIONAL | — |
| TIPO | VARCHAR2(25) | Tipo de configurações disponíveis. (CREEDENCIAS, CONFIGURAÇÕES)\t | OPERACIONAL | — |
| NOMECAMPO | VARCHAR2(50) | Nome do campo a ser utilizado na integração (ex: userrcode, id de loja...) | OPERACIONAL | — |
| VALOR | VARCHAR2(200) | Valor do campo a ser utilizado na integração. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
