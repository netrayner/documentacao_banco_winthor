# 📊 Tabela: PCETAPARECURSO

> **Descrição (Oracle):** Cadastro de recursos na etapa de produção

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| METODO | VARCHAR2(4) | Método de produção do produto master. | CHAVE PRIMÁRIA (PK) | — |
| CODPRODMASTER | NUMBER(6,0) | Código do produto master da produção. | CHAVE PRIMÁRIA (PK) | — |
| IDRECURSO | NUMBER(10,0) | Código do recurso da produção. | CHAVE PRIMÁRIA (PK) | — |
| CODETAPA | NUMBER(6,0) | Código da etapa da produção. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | CHAVE PRIMÁRIA (PK) | — |
| SEQUENCIAETAPA | NUMBER(4,0) | Sequencia da etapa na produção. | CHAVE PRIMÁRIA (PK) | — |
| TEMPOPREVISTO | NUMBER(18,6) | Tempo previsto de duração da etapa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
