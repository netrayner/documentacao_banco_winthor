# 📊 Tabela: PCFORNECAVALIAC

> **Descrição (Oracle):** Tabela de ficha de avaliação do fornecedor - Cabeçalho.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODAVALIACAO | NUMBER(10,0) | Indica o código da avaliação. | CHAVE PRIMÁRIA (PK) | — |
| CODFORNEC | NUMBER(6,0) | Indica o código do fornencedor. | OPERACIONAL | — |
| CODFUNC | NUMBER(6,0) | Indica o código do avaliador. | OPERACIONAL | — |
| DTAVALIACAO | DATE | Indica a data da avaliação. | OPERACIONAL | — |
| DTCOMPRA | DATE | Indica a data da compra avaliada. | OPERACIONAL | — |
| OBS | VARCHAR2(255) | Indica a observação da avaliação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
