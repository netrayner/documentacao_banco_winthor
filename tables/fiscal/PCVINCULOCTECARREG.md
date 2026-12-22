# 📊 Tabela: PCVINCULOCTECARREG

> **Descrição (Oracle):** Cabecalho vinculo CTE carregamento

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODVINCULO | NUMBER(10,0) | Chave do vinculo CTe Carregamento | OPERACIONAL | — |
| NUMTRANSENTCTE | NUMBER(10,0) | Numtransent do CTE que foi vinculado | CHAVE PRIMÁRIA (PK) | — |
| VLTOTALCTE | NUMBER(12,2) | Valor do CTE vinculado | OPERACIONAL | — |
| NUMCAR | NUMBER(8,0) | Número do carregamento vinculado | CHAVE PRIMÁRIA (PK) | — |
| VLTOTALCAR | NUMBER(14,2) | Valor total do carregamento | OPERACIONAL | — |
| VALIDADO | VARCHAR2(1) | Quando N informa que o vinculo não foi validado, S informa que houve uma validação | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
