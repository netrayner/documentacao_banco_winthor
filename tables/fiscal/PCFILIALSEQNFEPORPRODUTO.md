# 📊 Tabela: PCFILIALSEQNFEPORPRODUTO

> **Descrição (Oracle):** Repositório de sequenciais de nota por produto e filial.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(10,0) | Código do grupo | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(120) | Descrição do grupo | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial do agrupamento | CHAVE ESTRANGEIRA (FK) | [PCFILIAL](../core/PCFILIAL.md) |
| PROXNUMNOTA | NUMBER(10,0) | Próximo sequencial da nota | OPERACIONAL | — |
| PROXNUMSERIE | NUMBER(10,0) | Próximo sequencial da série | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
