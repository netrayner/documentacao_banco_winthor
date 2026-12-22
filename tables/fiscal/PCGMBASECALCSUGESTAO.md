# 📊 Tabela: PCGMBASECALCSUGESTAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinacao da parametrização atual | CHAVE PRIMÁRIA (PK) | [PCGMCOMBINACAO](../outros/PCGMCOMBINACAO.md) |
| NOMINAL | NUMBER(8,2) | Taxa nominal de crescimento | OPERACIONAL | — |
| AJUSTE | NUMBER(8,2) | Taxa de ajuste de preço | OPERACIONAL | — |
| ACRESCIMO | NUMBER(8,2) | Soma do nominal com ajuste | OPERACIONAL | — |
| CODMETA | NUMBER(10,0) | Código da meta | CHAVE PRIMÁRIA (PK) | [PCGMMETA](../vendas/PCGMMETA.md) |
| TOTALSAZONALMEDIA | NUMBER(15,2) | Total da sazonalidade média para essa combinação da meta | OPERACIONAL | — |
| VLPROJECAO | NUMBER(15,2) | Valor projetado para o mês de dezembro | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
