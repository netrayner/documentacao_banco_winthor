# 📊 Tabela: PCLIMCREDCOB

> **Descrição (Oracle):** Gravar limite de crédito por cobrança

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCLI | NUMBER(6,0) | Código do cliente | CHAVE PRIMÁRIA (PK) | [PCCLIENT](../core/PCCLIENT.md) |
| CODCOB | VARCHAR2(4) | Código da cobrança | CHAVE PRIMÁRIA (PK) | [PCCOB](../core/PCCOB.md) |
| LIMCRED | NUMBER(12,2) | Limite de crédito | OPERACIONAL | — |
| LIMCREDANT | NUMBER(10,6) | Este campo grava o limite de crédito anterior | OPERACIONAL | — |
| DTULTALTERACAO | DATE | Data da última alteração | OPERACIONAL | — |
| DTVENCLIMCRED | DATE | Data da vencimento limite de crédito | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
