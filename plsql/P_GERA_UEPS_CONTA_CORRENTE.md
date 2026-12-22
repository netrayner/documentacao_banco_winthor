# ⚙️ PROCEDURE: P_GERA_UEPS_CONTA_CORRENTE

**Tabelas `PC*` referenciadas:** [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCUEPSSALDOENT](../tables/financeiro/PCUEPSSALDOENT.md), [PCUEPSSALDOSAID](../tables/financeiro/PCUEPSSALDOSAID.md)

### Comentários do Código (Oracle)

```text
Programa criado para manter um conta corrente das saidas com relação
às entradas - UEPS
Deleção de movimentação do produto, período e filial
Apaga os registros de entrada do período informado em diante
Apaga os registros de saída do período informado em diante
Insere registro de controle de saída
```

### Assinaturas e Parâmetros

#### `P_GERA_UEPS_CONTA_CORRENTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCODPROD | IN | NUMBER |
| 5 | PQTMESES_ENT | IN | NUMBER |
| 6 | PCONSIDERAENTINVENTARIO | IN | VARCHAR2 |
| 7 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
