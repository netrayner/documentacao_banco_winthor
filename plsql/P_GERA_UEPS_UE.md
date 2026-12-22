# ⚙️ PROCEDURE: P_GERA_UEPS_UE

**Tabelas `PC*` referenciadas:** [PCDADOS1070_TEMP](../tables/outros/PCDADOS1070_TEMP.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCUEPSSAIDUE](../tables/outros/PCUEPSSAIDUE.md)

### Comentários do Código (Oracle)

```text
Programa criado para manter um conta corrente das saidas com relação
às entradas - UEPS
Deleção de movimentação do produto, período e filial
Apaga os registros de vínculos do período informado em diante
Insere registro de controle de saída
```

### Assinaturas e Parâmetros

#### `P_GERA_UEPS_UE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCODPROD | IN | NUMBER |
| 5 | PQTMESES_ENT | IN | NUMBER |
| 6 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
