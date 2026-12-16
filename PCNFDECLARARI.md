# 📊 Tabela: PCNFDECLARARI

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMITEMNF | NUMBER(3,0) | Número da ordem do produto. | OPERACIONAL | — |
| CODPRODNF | VARCHAR2(60) | Código do produto. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(120) | Decrição do produto. | OPERACIONAL | — |
| EAN | VARCHAR2(14) | Código EAN. | OPERACIONAL | — |
| NCM | VARCHAR2(8) | Código NCM. | OPERACIONAL | — |
| VALOR | NUMBER(15,2) | Valor do produto. | OPERACIONAL | — |
| CODREGISTRO | NUMBER(6,0) | Código de registro da NF. | CHAVE ESTRANGEIRA (FK) | [PCNFDECLARARC](PCNFDECLARARC.md) |
| CODPROD | NUMBER(6,0) | Código do produto no Winthor. | OPERACIONAL | — |
| CODTRIBSEFAZ | VARCHAR2(5) | Código do tipo de tributação por filial. | OPERACIONAL | — |
| VALORMULTIPLICADOR | NUMBER(15,2) | Recebe o número da nota gerada na devolução. | OPERACIONAL | — |
| VALORIMPOSTODECLARADO | NUMBER(15,2) | Valor do item da nota * valor multiplicador. | OPERACIONAL | — |
| ORIGMERCTRIB | VARCHAR2(1) | Informação da PCPRODFILIAL.ORIGMERCTRIB. | OPERACIONAL | — |
| CODFAB | VARCHAR2(30) | Código fábrica | OPERACIONAL | — |
| CODINTERNO | VARCHAR2(20) | Código Interno do produto | OPERACIONAL | — |
| PAISORIGEM | VARCHAR2(40) | País de Origem do produto | OPERACIONAL | — |
| LISTA_CODPROD_PA | VARCHAR2(300) | Neste campo deverá ser informado o código interno do contribuinte para o produto acabado incentivado constante no laudo técnico emitido pela Seplancti. | OPERACIONAL | — |
| LISTA_NCM_PA | VARCHAR2(500) | Neste campo deverá ser informado os códigos completo da NCM separado por vírgula (,) dos produtos acabados incentivado constante no laudo técnico emitido pela Seplancti | OPERACIONAL | — |
| TIPOMERC | VARCHAR2(2) | Tipo Mercadoria | OPERACIONAL | — |
| CODPAISORIGEM | NUMBER(6,0) | Código IBGE do País Origem | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
