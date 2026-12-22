# 📊 Tabela: PCESTCRCOMPENSACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| MES | VARCHAR2(2) | Mês do saldo por compensação | OPERACIONAL | — |
| ANO | VARCHAR2(4) | Ano do saldo por compensação | OPERACIONAL | — |
| CODBANCO | NUMBER(4,0) | Código do banco do saldo por compensação | OPERACIONAL | — |
| CODMOEDA | VARCHAR2(4) | Código da moeda do saldo por compensação | OPERACIONAL | — |
| VALORDEBITO | NUMBER(14,2) | Valor de debito do saldo por compensação | OPERACIONAL | — |
| VALORCREDITO | NUMBER(14,2) | Valor de credito do saldo por compensação | OPERACIONAL | — |
| DATASALDOINICIAL | DATE | Data do saldo inicial | OPERACIONAL | — |
| SALDO | NUMBER(14,2) | Saldo final por compensação | OPERACIONAL | — |
| SALDOINICIAL | NUMBER(14,2) | Saldo inicial por compensação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
