# 📊 Tabela: PCCONTALANCTOPADRAO

> **Descrição (Oracle):** Tabela contas movimentadas lançamentos padrões.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODLANCPADRAO | NUMBER(10,0) | Indica o código do lançamento. | CHAVE PRIMÁRIA (PK) | — |
| CODREDUZIDO_PC | VARCHAR2(12) | Indica o conta contábil. | CHAVE PRIMÁRIA (PK) | — |
| NATUREZA | VARCHAR2(1) | Indica a natureza da conta. | CHAVE PRIMÁRIA (PK) | — |
| CODHISTORICO | NUMBER(4,0) | Indica o código do historico. | OPERACIONAL | — |
| HIST_COMPL | VARCHAR2(200) | Indica o historico complementar. | OPERACIONAL | — |
| PERCENTUAL | NUMBER(10,3) | Indica o percentual do valor. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
