# 📊 Tabela: PCFORNECAVALIAI

> **Descrição (Oracle):** Tabela de ficha de avaliação do fornecedor - Perguntas.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAVALIACAO | NUMBER(10,0) | Indica o código da avaliação. | CHAVE PRIMÁRIA (PK) | [PCFORNECAVALIAC](PCFORNECAVALIAC.md) |
| CODPERGUNTA | NUMBER(6,0) | Indica o código da pergunta. | CHAVE PRIMÁRIA (PK) | [PCPERGUNTAS](../outros/PCPERGUNTAS.md) |
| RESPOSTA | VARCHAR2(1) | Indica a resposta. | OPERACIONAL | — |
| JUSTIFICATIVA | VARCHAR2(255) | Indica a justificativa da avaliação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
