# 📊 Tabela: PCCOMPOSICAORECURSO

> **Descrição (Oracle):** Tabela de Recursos de produção por Composição.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODFILIAL | VARCHAR2(2) | Refere-se ao código da filial da composição. | CHAVE PRIMÁRIA (PK) | — |
| IDRECURSO | NUMBER(10,0) | Refere-se ao código do recurso de produção. | CHAVE PRIMÁRIA (PK) | — |
| CODPRODMASTER | NUMBER(6,0) | Código do produto a ser produzido. | CHAVE PRIMÁRIA (PK) | — |
| METODO | VARCHAR2(4) | Método de formulação do produto formulado. | CHAVE PRIMÁRIA (PK) | — |
| QTRECURSO | NUMBER(18,6) | Quantidade de recurso utilizado na produção. | OPERACIONAL | — |
| UTILIZAETAPA | VARCHAR2(1) | Define se o recurso será contabilizado na produção. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
