# ⚙️ FUNCTION: F_RESSARC_REL38_1017_N

**Tabelas `PC*` referenciadas:** [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVSAID_SII](../tables/outros/PCMOVSAID_SII.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABTRIBENT](../tables/outros/PCTABTRIBENT.md), [PCTRIBENTRADA](../tables/compras/PCTRIBENTRADA.md), [PCTRIBFIGURA](../tables/fiscal/PCTRIBFIGURA.md)

### Comentários do Código (Oracle)

```text
Busca os dados conforme foi calculado o PEPS
Informações Entradas
Informações Saída
Valores Calculados e Ressarcimento
```

### Assinaturas e Parâmetros

#### `F_RESSARC_REL38_1017_N`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDATA1 | IN | DATE |
| 3 | PDATA2 | IN | DATE |
| 4 | PNUMTRANSACAO | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
