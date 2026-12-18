# 📊 Tabela: PCDSLREMVARIAVELI

> **Descrição (Oracle):** Tabela auxiliar apuração remuneração variável — Itens

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDAPURACAO | NUMBER(8,0) | Identificação apuração remuneração variável. | CHAVE ESTRANGEIRA (FK) | [PCDSLREMVARIAVELC](PCDSLREMVARIAVELC.md) |
| CODUSUR | NUMBER(4,0) | Código do RCA. | OPERACIONAL | — |
| VLVENDAPREV | NUMBER(18,4) | Meta valor venda. | OPERACIONAL | — |
| VLFATURADO | NUMBER(18,4) | Realizado valor faturado. | OPERACIONAL | — |
| PREMIO | NUMBER(18,4) | Valor do prêmio. | OPERACIONAL | — |
| TIPOAPURACAO | NUMBER(1,0) | Tipo apuração. | OPERACIONAL | — |
| CODFORNEC | NUMBER(6,0) | Código do fornecedor. | OPERACIONAL | — |
| MIXPREV | NUMBER(6,0) | Meta mix. | OPERACIONAL | — |
| QTPONTOS | NUMBER(8,2) | Quantidade de pontos. | OPERACIONAL | — |
| CLIPOS | NUMBER(6,0) | Realizado clientes positivados. | OPERACIONAL | — |
| CLIPOSPREV | NUMBER(6,0) | Meta clientes positivados. | OPERACIONAL | — |
| VLMINVENDAPOS | NUMBER(8,0) | Meta valor mínimo da venda para positivar. | OPERACIONAL | — |
| CONTMIX | NUMBER(6,0) | Contagem mix. | OPERACIONAL | — |
| CODLINHA | NUMBER(6,0) | Código linha de produto. | OPERACIONAL | — |
| CODPROD | NUMBER(6,0) | Código do produto. | OPERACIONAL | — |
| CODRAMO | NUMBER(6,0) | Código ramo de atividade. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
