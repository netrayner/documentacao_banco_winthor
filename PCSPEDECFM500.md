# 📊 Tabela: PCSPEDECFM500

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| IDM010 | NUMBER(8,0) | ID da conta relacionada da parte B | CHAVE PRIMÁRIA (PK) | [PCSPEDECFM010](PCSPEDECFM010.md) |
| TIPOTRIBUTO | CHAR(1) | I=Imposto de Renda Pessoa Jurídica | OPERACIONAL | — |
| SALDOINICIAL | NUMBER(22,4) | Saldo inicial da conta da parte B | OPERACIONAL | — |
| SALDOINICIALDC | CHAR(1) | Sinal (D/C) do saldo inicial | OPERACIONAL | — |
| LANCAMENTOSPARTEA | NUMBER(22,4) | Lançamentos da conta na parte A | OPERACIONAL | — |
| LANCAMENTOSPARTEADC | CHAR(1) | Sinal (D/C) dos lançamentos da conta na parte A | OPERACIONAL | — |
| LANCAMENTOSPARTEB | NUMBER(22,4) | Lançamentos da conta na parte B | OPERACIONAL | — |
| LANCAMENTOSPARTEBDC | CHAR(1) | Sinal (D/C) dos lançamentos da conta na parte B | OPERACIONAL | — |
| SALDOFINAL | NUMBER(22,4) | Saldo final calculado | OPERACIONAL | — |
| SALDOFINALDC | CHAR(1) | Sinal (D/C) do saldo final | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Cód da filial do lançamento | CHAVE PRIMÁRIA (PK) | — |
| TIPOPERIODO | CHAR(1) | T = período trimestral ou A = período anual | CHAVE PRIMÁRIA (PK) | — |
| PERIODOLANC | NUMBER(2,0) | 1 a 4 para período trimestral e 1 a 12 para período anual | CHAVE PRIMÁRIA (PK) | — |
| ANO | NUMBER(4,0) | Ano do lançamento | CHAVE PRIMÁRIA (PK) | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | CHAVE PRIMÁRIA (PK) | — |

---
*Documentação gerada automaticamente.*
