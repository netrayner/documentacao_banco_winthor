# 📊 Tabela: PCAUXLAN

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ANO | NUMBER(4,0) | ANO | CHAVE PRIMÁRIA (PK) | — |
| CODCONTA | NUMBER(10,0) | ANO | CHAVE PRIMÁRIA (PK) | — |
| VLMES1 | NUMBER(16,2) | VLMES1 | OPERACIONAL | — |
| VLMES2 | NUMBER(16,2) | VLMES2 | OPERACIONAL | — |
| VLMES3 | NUMBER(16,2) | VLMES3 | OPERACIONAL | — |
| VLMES4 | NUMBER(16,2) | VLMES4 | OPERACIONAL | — |
| VLMES5 | NUMBER(16,2) | VLMES5 | OPERACIONAL | — |
| VLMES6 | NUMBER(16,2) | VLMES6 | OPERACIONAL | — |
| VLMES7 | NUMBER(16,2) | VLMES7 | OPERACIONAL | — |
| VLMES8 | NUMBER(16,2) | VLMES8 | OPERACIONAL | — |
| VLMES9 | NUMBER(16,2) | VLMES9 | OPERACIONAL | — |
| VLMES10 | NUMBER(16,2) | VLMES10 | OPERACIONAL | — |
| VLMES11 | NUMBER(16,2) | VLMES11 | OPERACIONAL | — |
| VLMES12 | NUMBER(16,2) | VLMES12 | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód.Filial | CHAVE PRIMÁRIA (PK) | — |
| TIPOREGIME | VARCHAR2(10) | Define se o registro se refere ao regime de caixa ou de competência. | CHAVE PRIMÁRIA (PK) | — |
| TV10MES01 | NUMBER(16,4) | Transações do tipo TV10 no Mês 01 | OPERACIONAL | — |
| TV10MES02 | NUMBER(16,4) | Transações do tipo TV10 no Mês 02 | OPERACIONAL | — |
| TV10MES03 | NUMBER(16,4) | Transações do tipo TV10 no Mês 03 | OPERACIONAL | — |
| TV10MES04 | NUMBER(16,4) | Transações do tipo TV10 no Mês 04 | OPERACIONAL | — |
| TV10MES05 | NUMBER(16,4) | Transações do tipo TV10 no Mês 05 | OPERACIONAL | — |
| TV10MES06 | NUMBER(16,4) | Transações do tipo TV10 no Mês 06 | OPERACIONAL | — |
| TV10MES07 | NUMBER(16,4) | Transações do tipo TV10 no Mês 07 | OPERACIONAL | — |
| TV10MES08 | NUMBER(16,4) | Transações do tipo TV10 no Mês 08 | OPERACIONAL | — |
| TV10MES09 | NUMBER(16,4) | Transações do tipo TV10 no Mês 09 | OPERACIONAL | — |
| TV10MES10 | NUMBER(16,4) | Transações do tipo TV10 no Mês 10 | OPERACIONAL | — |
| TV10MES11 | NUMBER(16,4) | Transações do tipo TV10 no Mês 11 | OPERACIONAL | — |
| TV10MES12 | NUMBER(16,4) | Transações do tipo TV10 no Mês 12 | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Balancete 12 Meses (Rotina 125):**
  - Contas sintéticas de topo usadas para conciliação de períodos fechados: `101` (Venda Faturada), `102` (CMV Venda), `105` (Devolução), `106` (CMV Devolução) e `990` (Total de Despesas).
  - Preserve o sinal algébrico dos valores (sem `ABS`) para que recuperações de despesas e descontos obtidos abatam o saldo conforme a Rotina 125.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
