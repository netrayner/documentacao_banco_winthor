# 📊 Tabela: PCPRESTDNI

> **Descrição (Oracle):** Relacionamento de títulos recebidos através de DNI.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA | NUMBER(10,0) | Núm. Transação venda titulo. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Núm.  Prestação do título. | OPERACIONAL | — |
| VALOR | NUMBER(14,2) | Valor associação. | OPERACIONAL | — |
| NUMTRANSBAIXA | NUMBER(10,0) | Núm. Transação da baixa. | OPERACIONAL | — |
| DTBAIXA | DATE | Data da baixa. | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco. | OPERACIONAL | — |
| NUMDOC | VARCHAR2(20) | Núm. Identificação. | OPERACIONAL | — |
| NUMTRANSORIGEM | NUMBER(10,0) | Núm. Transação do lançamento DNI. | OPERACIONAL | — |
| NUMTRANSESTORNO | NUMBER(10,0) | Núm. Transação do estorno baixa. | OPERACIONAL | — |
| DTESTORNOBAIXA | DATE | Data do estorno da baixa. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
