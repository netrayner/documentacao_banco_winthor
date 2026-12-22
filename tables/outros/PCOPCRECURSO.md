# 📊 Tabela: PCOPCRECURSO

> **Descrição (Oracle):** Tabela de recursos por produção.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMOP | NUMBER(8,0) | Número da Ordem de Produção. | CHAVE PRIMÁRIA (PK) | — |
| IDRECURSO | NUMBER(10,0) | Código do Recurso utilizado na etapa. | CHAVE PRIMÁRIA (PK) | — |
| CODETAPA | NUMBER(6,0) | Código da etapa utilizada na produção. | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Código da filial da produção. | CHAVE PRIMÁRIA (PK) | — |
| QTPREVISTA | NUMBER(18,6) | Quantidade de Recursos Prevista. | OPERACIONAL | — |
| QTREALIZADA | NUMBER(18,6) | Quantidade de Recursos Realizados. | OPERACIONAL | — |
| CUSTOPREVISTO | NUMBER(18,6) | Custo dos recursos Previstos. | OPERACIONAL | — |
| CUSTOREALIZADO | NUMBER(18,6) | Custo dos recursos Realizados. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
