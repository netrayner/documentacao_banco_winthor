# 📊 Tabela: PCHISTCOBI

> **Descrição (Oracle):** Tabela de itens de histórico de cobranças

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMREGCOB | NUMBER(10,0) | Número do registro de cobrança. | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial. | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número de transação de venda. | OPERACIONAL | — |
| DUPLIC | NUMBER(10,0) | Número de duplicata. | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Parcela. | OPERACIONAL | — |
| DTVENC | DATE | Data de vencimento. | OPERACIONAL | — |
| ATRASO | NUMBER(6,0) | Dias de atraso. | OPERACIONAL | — |
| VALOR | NUMBER(10,2) | Valor do título. | OPERACIONAL | — |
| VALORPREV | NUMBER(10,2) | Valor previsto do título. | OPERACIONAL | — |
| CODCOB | VARCHAR2(4) | Código de cobrança. | OPERACIONAL | — |
| DTPROXCONTATO | DATE | Data do próximo contato | OPERACIONAL | — |
| CODSTATUSCOB | NUMBER(4,0) | indica a situação da cobrança do título | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
