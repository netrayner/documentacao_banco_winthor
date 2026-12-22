# ⚙️ PROCEDURE: P_GERA_VINCULO_UE_PROD_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCAPAVINCULOENTPRODESTOQUE](../tables/fiscal/PCCAPAVINCULOENTPRODESTOQUE.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCUEPSSALDOENT](../tables/financeiro/PCUEPSSALDOENT.md), [PCVINCULOENTPRODESTOQUE](../tables/fiscal/PCVINCULOENTPRODESTOQUE.md)

### Comentários do Código (Oracle)

```text
Programa criado para manter um conta corrente das saidas com relação
às entradas - UEPS
Deleção de movimentação do produto, período e filial
Apaga os registros de entrada do período informado em diante
```

### Assinaturas e Parâmetros

#### `P_GERA_VINCULO_UE_PROD_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINVENTARIO | IN | DATE |
| 3 | PQTESTOQUE | IN | NUMBER |
| 4 | PCODPROD | IN | NUMBER |
| 5 | PCODSEQVINCULO | IN | NUMBER |
| 6 | PPROCESSARENTRADABONIFICADA | IN | VARCHAR2 |
| 7 | PCST_REGH020 | IN | VARCHAR2 |
| 8 | PSOMENTEENTRADASCOMST | IN | VARCHAR2 |
| 9 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
