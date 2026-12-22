# 📊 Tabela: PCELEMENTOFORMULATINTA

> **Descrição (Oracle):** Tabela de Elementos da Fórmula de Tintas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMAQUINA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CHAVEPRINCIPAL | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODFORMULA | VARCHAR2(25) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CODPRODTINTA | VARCHAR2(40) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| ORDEM | NUMBER(8,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| QTD_GRAMA | NUMBER(12,6) | Sem descrição | OPERACIONAL | — |
| CODBASE | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| QTD1 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTD2 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTD3 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTD4 | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| QTDETINTAML | NUMBER(18,6) | Sem descrição | OPERACIONAL | — |
| SITUACAO | VARCHAR2(1) | situação da formula de tinta | CHAVE PRIMÁRIA (PK) | — |
| TIPOEMBALAGEMORIGINAL | VARCHAR2(2) | tipo de embalagem\ttipo de embalagem da tinta | OPERACIONAL | — |
| QTDETINTAML_QUARTO | NUMBER(18,6) | qtde de tinta em ML para um quarto de tinta\tqtde de tinta em ML para um quarto de tinta | OPERACIONAL | — |
| QTDETINTAML_GALAO | NUMBER(18,6) | qtde de tinta em ML para um galao de tinta\tqtde de tinta em ML para um galao de tinta | OPERACIONAL | — |
| QTDETINTAML_LATA | NUMBER(18,6) | qtde de tinta em ML para uma lata de tinta\tqtde de tinta em ML para uma lata de tinta | OPERACIONAL | — |
| QTD1_QUARTO | NUMBER(4,0) | qtde de tinta em Pulso para um quarto de tinta\tqtde de tinta em Pulso para um quarto de tinta | OPERACIONAL | — |
| QTD2_QUARTO | NUMBER(4,0) | qtde de tinta em Pulso para um quarto de tinta\tqtde de tinta em Pulso para um quarto de tinta | OPERACIONAL | — |
| QTD3_QUARTO | NUMBER(4,0) | qtde de tinta em Pulso para um quarto de tinta\tqtde de tinta em Pulso para um quarto de tinta | OPERACIONAL | — |
| QTD4_QUARTO | NUMBER(4,0) | qtde de tinta em Pulso para um quarto de tinta\tqtde de tinta em Pulso para um quarto de tinta | OPERACIONAL | — |
| QTD1_GALAO | NUMBER(4,0) | qtde de tinta em Pulso para um galao de tinta\tqtde de tinta em Pulso para um galao de tinta | OPERACIONAL | — |
| QTD2_GALAO | NUMBER(4,0) | qtde de tinta em Pulso para um galao de tinta\tqtde de tinta em Pulso para um galao de tinta | OPERACIONAL | — |
| QTD3_GALAO | NUMBER(4,0) | qtde de tinta em Pulso para um galao de tinta\tqtde de tinta em Pulso para um galao de tinta | OPERACIONAL | — |
| QTD4_GALAO | NUMBER(4,0) | qtde de tinta em Pulso para um galao de tinta\tqtde de tinta em Pulso para um galao de tinta | OPERACIONAL | — |
| QTD1_LATA | NUMBER(4,0) | qtde de tinta em Pulso para uma lata de tinta\tqtde de tinta em Pulso para uma lata de tinta | OPERACIONAL | — |
| QTD2_LATA | NUMBER(4,0) | qtde de tinta em Pulso para uma lata de tinta\tqtde de tinta em Pulso para uma lata de tinta | OPERACIONAL | — |
| QTD3_LATA | NUMBER(4,0) | qtde de tinta em Pulso para uma lata de tinta\tqtde de tinta em Pulso para uma lata de tinta | OPERACIONAL | — |
| QTD4_LATA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| INFOTINTAML_QUARTO | VARCHAR2(150) | INFORMAÇÃO  CÁLCULO ML QUARTO | OPERACIONAL | — |
| INFOTINTAML_GALAO | VARCHAR2(150) | INFORMAÇÃO  CÁLCULO ML GALÃO | OPERACIONAL | — |
| INFOTINTAML_LATA | VARCHAR2(150) | INFORMAÇÃO  CÁLCULO ML LATA | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
