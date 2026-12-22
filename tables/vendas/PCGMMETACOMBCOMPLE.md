# 📊 Tabela: PCGMMETACOMBCOMPLE

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATA | DATE | Data da combinação da meta | CHAVE ESTRANGEIRA (FK) | [PCGMMETACOMB](PCGMMETACOMB.md) |
| CODCOMBINACAO | NUMBER(10,0) | Código da combinação da meta | CHAVE ESTRANGEIRA (FK) | [PCGMMETACOMB](PCGMMETACOMB.md) |
| CODMETA | NUMBER(10,0) | Código da meta | CHAVE ESTRANGEIRA (FK) | [PCGMMETACOMB](PCGMMETACOMB.md) |
| PERCOMMOV | NUMBER(12,6) | Percentual de comissão da movimentação | OPERACIONAL | — |
| VLFATPORPERCOM | NUMBER(12,2) | Valor faturado utilizado no percentual de comissão | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
