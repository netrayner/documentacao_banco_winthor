# 📊 Tabela: PCCOBECF

> **Descrição (Oracle):** Tabela de cadastro de cobranças parceladas. Alimentada através da rotina 2077.

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOB | VARCHAR2(4) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PARCELA | NUMBER(4,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| PERJUROS | NUMBER(6,2) | Sem descrição | OPERACIONAL | — |
| CODOPERADORACARTAO | VARCHAR2(6) | Campo para armazenar o código da operadora de cartão associada à cobrança. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
