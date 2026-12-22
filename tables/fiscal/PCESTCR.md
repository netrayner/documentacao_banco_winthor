# 📊 Tabela: PCESTCR

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBANCO | NUMBER(4,0) | Código de banco ou caixa. | CHAVE PRIMÁRIA (PK) | — |
| CODCOB | VARCHAR2(4) | Código da moeda (nessa tabela é representada por moeda e não cobrança). | CHAVE PRIMÁRIA (PK) | — |
| VALOR | NUMBER(16,2) | Valor do saldo final padrao por conciliação. | OPERACIONAL | — |
| VALORCONCILIADO | NUMBER(16,2) | Valor Conciliado | OPERACIONAL | — |
| DTULTCONCILIA | DATE | Data da ultima conciliação. | OPERACIONAL | — |
| VALORSALDOTOTALCONCIL | NUMBER(16,2) | Valor do novo saldo final por conciliação. | OPERACIONAL | — |
| VALORSALDOTOTALCOMP | NUMBER(16,2) | Valor do novo saldo final por compensação. | OPERACIONAL | — |
| VALORCOMPENSADO | NUMBER(16,2) | Valor de saldo somente de compensados. | OPERACIONAL | — |
| DTULTCOMPENSACAO | DATE | Data da ultima compensação. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
