# 📊 Tabela: PCREINFR2060I

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador | CHAVE PRIMÁRIA (PK) | — |
| R2060C_ID | NUMBER(8,0) | Identificador R2060 cabeçalho | CHAVE ESTRANGEIRA (FK) | [PCREINFR2060C](PCREINFR2060C.md) |
| STATUS | VARCHAR2(100) | Status | OPERACIONAL | — |
| CODATIVECON | VARCHAR2(8) | Codigo CNAE | OPERACIONAL | — |
| VLRRECBRUTAATIV | NUMBER(12,2) | Valor receita bruta atividade | OPERACIONAL | — |
| VLREXCRECBRUTA | NUMBER(12,2) | Valor exclusão receita bruta | OPERACIONAL | — |
| VLRADICRECBRUTA | NUMBER(12,2) | Valor adicional de receita bruta | OPERACIONAL | — |
| VLRBCCPRB | NUMBER(12,2) | Valor base contribuição previdenciaria | OPERACIONAL | — |
| VLRCPRBAPUR | NUMBER(12,2) | Valor contribuição previdenciaria apurada | OPERACIONAL | — |
| VLRPROCESSO | NUMBER(12,2) | Valor do processo | OPERACIONAL | — |
| RETIFICACAO | VARCHAR2(1) | Controle de processo em retificação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
