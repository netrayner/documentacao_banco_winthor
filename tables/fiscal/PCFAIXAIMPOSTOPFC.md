# 📊 Tabela: PCFAIXAIMPOSTOPFC

> **Descrição (Oracle):** Faixa de impostos pessoa física cabeçalho

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código | OPERACIONAL | — |
| DATAINICIO | DATE | Data de inicio da faixa | OPERACIONAL | — |
| DATAFIM | DATE | Data final da faixa | OPERACIONAL | — |
| IMPOSTO | VARCHAR2(10) | Imposto | OPERACIONAL | — |
| OBS | VARCHAR2(200) | Observação | OPERACIONAL | — |
| VLDEDUCAODEP | NUMBER(18,2) | Valor de dedução dependente | OPERACIONAL | — |
| DTEXCLUSAO | DATE | Data de exclusão | OPERACIONAL | — |
| CODFUNCEXCLUSAO | NUMBER(8,0) | Código do funcionário da exclusão | OPERACIONAL | — |
| PERCBASE | NUMBER(18,2) | Percentual base | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
