# 📊 Tabela: PCGRFISCAL

> **Descrição (Oracle):** Gerador de relatório fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELATORIO | NUMBER(4,0) | Código do Relatório | CHAVE PRIMÁRIA (PK) | — |
| TITULO | VARCHAR2(200) | Título do Relatório | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | Tipo de Movimentação(E-Entrada, S-Saída) | OPERACIONAL | — |
| ORDEM | VARCHAR2(1000) | Ordenação dos Campos(ORDER BY) | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
