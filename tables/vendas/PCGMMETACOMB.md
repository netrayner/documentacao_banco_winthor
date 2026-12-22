# 📊 Tabela: PCGMMETACOMB

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da meta | CHAVE PRIMÁRIA (PK) | — |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinação | CHAVE PRIMÁRIA (PK) | [PCGMCOMBINACAO](../outros/PCGMCOMBINACAO.md) |
| CODMETA | NUMBER(10,0) | Código da meta | CHAVE PRIMÁRIA (PK) | [PCGMMETA](PCGMMETA.md) |
| CODTIPOMETA | NUMBER(10,0) | Código do tipo de meta | OPERACIONAL | — |
| CODINDICADOR | NUMBER(10,0) | Código do indicador | OPERACIONAL | — |
| VALOR | NUMBER(12,2) | Valor previsto | OPERACIONAL | — |
| DTFECHAMENTO | DATE | Data do fechamento da meta | OPERACIONAL | — |
| DTPREMIACAO | DATE | Data do fechamento da apuração do prêmio | OPERACIONAL | — |
| REALIZADO | NUMBER(15,2) | Valor realizado | OPERACIONAL | — |
| VLCOMISSAO | NUMBER(16,6) | Valor da comissão por indicador | OPERACIONAL | — |
| VLFATURADO | NUMBER(15,2) | Valor faturado por indicador | OPERACIONAL | — |
| ITEMNOVOADD | VARCHAR2(1) | Se novo item será adicionado a meta | OPERACIONAL | — |
| DTITEMNOVOADD | DATE | Data da adição do item novo | OPERACIONAL | — |
| NOMECOMBENTIDADE | VARCHAR2(1000) | Nome da combinação da entidade da meta | OPERACIONAL | — |
| PERCATINGIDO | NUMBER(15,2) | Percentual atingido | OPERACIONAL | — |
| PERCOMPORIND | NUMBER(15,2) | Percentual de comissão por indicador | OPERACIONAL | — |
| FAIXAINI | NUMBER(8,2) | Faixa inicial | OPERACIONAL | — |
| FAIXAFIM | NUMBER(8,2) | Faixa final | OPERACIONAL | — |
| SUBTOTAL | NUMBER(15,2) | Valor subtotal do indicador | OPERACIONAL | — |
| PERCPESOINDNIVELATING | NUMBER(15,2) | Percentual do peso do nivel atingido | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
