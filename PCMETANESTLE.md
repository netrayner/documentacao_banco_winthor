# 📊 Tabela: PCMETANESTLE

> **Descrição (Oracle):** Tabela de para gravar as metas de cobertura, positivação e prospecção por vendedor.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODUSUR | NUMBER(4,0) | Indica o código do vendedor. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Indica o código da filial. | CHAVE PRIMÁRIA (PK) | — |
| DATA | DATE | Indica a data da meta a ser cumprida. | CHAVE PRIMÁRIA (PK) | — |
| QTCOBERTURA | NUMBER(6,0) | Indica a quantidade prevista de clientes cobertos. | OPERACIONAL | — |
| QTPOSITIVACAO | NUMBER(6,0) | Indica a quantidade prevista de clientes positivados. | OPERACIONAL | — |
| QTPROSPECCAO | NUMBER(6,0) | Indica a quantidade prevista prospecção de novos clientes. | OPERACIONAL | — |
| QTPROSPECCAOFINAL | NUMBER(6,0) | Indica o objetivo de clientes a prospectar. | OPERACIONAL | — |
| VLMETAMIXPILAR | NUMBER(12,2) | Valor de meta para os produtos pertencentes a linha mix pilar | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
