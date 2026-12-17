# 📊 Tabela: PCGRFISCALESP

> **Descrição (Oracle):** Gerador de relatório fiscal

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODRELATORIO | NUMBER(4,0) | CÓDIGO DO RELATORIO | CHAVE PRIMÁRIA (PK) | — |
| TITULO | VARCHAR2(200) | TITULO DO RELATORIO | OPERACIONAL | — |
| TIPOMOV | VARCHAR2(1) | TIPO DE MOVIMENTAÇÃO(E-ENTRADA, S-SAÍDA) | OPERACIONAL | — |
| ORDEM | VARCHAR2(1000) | ORDENAÇÃO DOS CAMPOS(ORDER BY) | OPERACIONAL | — |
| VINCULO | VARCHAR2(1) | Vincular entrada a ultima entrada ou metodo PEPS | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
