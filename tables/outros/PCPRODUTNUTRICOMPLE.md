# 📊 Tabela: PCPRODUTNUTRICOMPLE

> **Descrição (Oracle):** Gravar o complemento das informações nutricionais da embalagem de um produto

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAUXILIAR | NUMBER(16,0) | Código auxiliar | CHAVE PRIMÁRIA (PK) | — |
| PORCAO | VARCHAR2(35) | Porção da embalagem | CHAVE PRIMÁRIA (PK) | — |
| NOMEINFNUTRI | VARCHAR2(60) | Nome da informação nutricional | CHAVE PRIMÁRIA (PK) | — |
| QTPORCAO | NUMBER(8,3) | Quantidade da porção | OPERACIONAL | — |
| VALORDIARIO | NUMBER(8,3) | Valor diário recomendado | OPERACIONAL | — |
| UNMEDIDA | VARCHAR2(40) | Unidade de medida do componente nutricional | OPERACIONAL | — |
| CODUNMEDIDA | VARCHAR2(1) | Código da unidade de medida caseira | OPERACIONAL | — |
| QTMEDCASEIRA | VARCHAR2(2) | Quantidade da unidade de medida caseira | OPERACIONAL | — |
| PARTDECMEDCASEIRA | VARCHAR2(1) | Parte decimal da medida caseira | OPERACIONAL | — |
| NOMEMEDCASEIRA | VARCHAR2(30) | Nome medida caseira | OPERACIONAL | — |
| CODMEDCASEIRA | VARCHAR2(2) | Código medida caseira | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
