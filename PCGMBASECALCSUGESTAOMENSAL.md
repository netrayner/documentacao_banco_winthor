# 📊 Tabela: PCGMBASECALCSUGESTAOMENSAL

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODMETA | NUMBER(10,0) | Código da meta | CHAVE PRIMÁRIA (PK) | [PCGMMETA](PCGMMETA.md) |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinacao da parametrização atual | CHAVE PRIMÁRIA (PK) | [PCGMCOMBINACAO](PCGMCOMBINACAO.md) |
| DATA | DATE | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| VLSAZONALIDADE | NUMBER(8,2) | Valor da taxa de sazonalidade aplicada | OPERACIONAL | — |
| VLPROPOSTO | NUMBER(12,2) | Valor proposto calculado de acordo com o histórico, taxas e sazonalidade, sugerido para meta | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
