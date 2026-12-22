# 📊 Tabela: PCREMESSAPRODUCAO

> **Descrição (Oracle):** Tabela de Remessa de produção gerada pela rotina 1605

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data atual da inserção | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(20) | Filial da emissão da remessa | OPERACIONAL | — |
| QUANTIDADE | NUMBER(20,6) | Quantidade de itens inseridos na remessa | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | STATUS DA REMESSA | OPERACIONAL | — |
| DTCANCEL | DATE | Data de cancelamento | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(250) | Descrição Curta | OPERACIONAL | — |
| NUMREMESSA | NUMBER(20,0) | Identificador da remessa | CHAVE PRIMÁRIA (PK) | — |
| OBS | VARCHAR2(1000) | Observação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
