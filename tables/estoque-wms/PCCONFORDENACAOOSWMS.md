# 📊 Tabela: PCCONFORDENACAOOSWMS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODORDENACAO | NUMBER(4,0) | Código da ordenação | CHAVE PRIMÁRIA (PK) | — |
| CODOS | NUMBER(4,0) | Código do tipo da o.s. | OPERACIONAL | — |
| TIPO_DOC | VARCHAR2(2) | Tipo do documento - o.s./etiqueta | OPERACIONAL | — |
| OPERACAO | VARCHAR2(1) | Tipo da operação - entrada/saída | OPERACIONAL | — |
| AGRUPAMENTO | VARCHAR2(2) | Agrupamento definito - vários | OPERACIONAL | — |
| ORDERBY | VARCHAR2(250) | Cláusula order by final | OPERACIONAL | — |
| ORDERBY_ITENS | VARCHAR2(250) | Ordenação dos itens da OS | OPERACIONAL | — |
| TIPO_CONF_ORDERBY_ITENS | CHAR(2) | Tipo de configuração utilizada para ordernação dos itens | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
