# ⚙️ PACKAGE: PKG_GESTAOMETA

**Tabelas `PC*` referenciadas:** [PCFILIAL](../tables/core/PCFILIAL.md), [PCGMCOMBITEM](../tables/outros/PCGMCOMBITEM.md), [PCGMCONFIGHISTORICOPARAM](../tables/fiscal/PCGMCONFIGHISTORICOPARAM.md), [PCGMDADOSHISTORICOITEM](../tables/fiscal/PCGMDADOSHISTORICOITEM.md), [PCGMFILTROTIPOMETA](../tables/vendas/PCGMFILTROTIPOMETA.md), [PCGMINDICADOR](../tables/outros/PCGMINDICADOR.md), [PCGMMETA](../tables/vendas/PCGMMETA.md), [PCGMMETACOMB](../tables/vendas/PCGMMETACOMB.md), [PCGMMETACOMBCOMPLE](../tables/vendas/PCGMMETACOMBCOMPLE.md), [PCGMMETACONSOLIDADA](../tables/vendas/PCGMMETACONSOLIDADA.md), [PCGMMETAGLOBALTEMP](../tables/vendas/PCGMMETAGLOBALTEMP.md), [PCGMPARAMCOMB](../tables/outros/PCGMPARAMCOMB.md), [PCGMPARAMETRO](../tables/outros/PCGMPARAMETRO.md), [PCGMPARAMMETA](../tables/vendas/PCGMPARAMMETA.md), [PCGMPERFIL](../tables/outros/PCGMPERFIL.md), [PCGMPERIODO](../tables/outros/PCGMPERIODO.md), [PCGMPREMIO](../tables/outros/PCGMPREMIO.md), [PCGMPREMIOCOMB](../tables/outros/PCGMPREMIOCOMB.md), [PCGMPREMIONIVEL](../tables/outros/PCGMPREMIONIVEL.md)

### Comentários do Código (Oracle)

```text
Author  : DEYVID.COSTA
Created : 10/01/2019 15:19:30
Purpose :
```

### Assinaturas e Parâmetros

#### `APURACAOMETA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODMETA | IN | NUMBER |
| 2 | PNCODTIPOMETA | IN | NUMBER |
| 3 | PNCODINDICADOR | IN | NUMBER |
| 4 | PDDATAINI | IN | DATE |
| 5 | PDDATAFIM | IN | DATE |

#### `APURACAOPREMIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODMETA | IN | NUMBER |
| 2 | PSCODENTIDADE | IN | VARCHAR2 |
| 3 | PSTIPOBONUS | IN | VARCHAR2 |
| 4 | PNSOMAPESONIVEL | IN | NUMBER |
| 5 | PDDATAINI | IN | DATE |
| 6 | PDDATAFIM | IN | DATE |

#### `F_RETORNARSQLENTIDADEIN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNPARAMMETA | IN | NUMBER |
| 2 | PNCODTIPOMETA | IN | NUMBER |
| 3 | PNCODENTIDADEMETA | IN | NUMBER |
| 4 | PSCODFILIAL | IN | VARCHAR2 |

#### `METAPREVISTAPORINDICADOR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODMETA | IN | NUMBER |
| 2 | PNCODTIPOMETA | IN | NUMBER |
| 3 | PNCODINDICADOR | IN | NUMBER |
| 4 | PDDATAINI | IN | DATE |
| 5 | PDDATAFIM | IN | DATE |

#### `PKG_GESTAOMETA`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
