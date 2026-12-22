# ⚙️ PACKAGE: PKG_CANCELARDESDOBRAMENTO

**Tabelas `PC*` referenciadas:** [PCDESDMAP](../tables/outros/PCDESDMAP.md), [PCDESDPREST](../tables/fiscal/PCDESDPREST.md)

### Assinaturas e Parâmetros

#### `PCPREST_INSERIR_PCDESDMAP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPROCESSO | IN | VARCHAR2 |
| 2 | PNUMTRANSVENDADEST | IN | NUMBER |
| 3 | PPRESTDEST | IN | VARCHAR2 |
| 4 | PNUMTRANSVENDAORIG | IN | NUMBER |
| 5 | PPRESTORIG | IN | VARCHAR2 |

#### `PCPREST_INSERIR_PCDESDPREST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMTRANSVENDA | IN | NUMBER |
| 2 | PPREST | IN | VARCHAR2 |
| 3 | PCODCOB | IN | VARCHAR2 |
| 4 | PDTCXMOT | IN | DATE |
| 5 | PDTFECHA | IN | DATE |
| 6 | PDTBAIXA | IN | DATE |
| 7 | PDTLANCCH | IN | DATE |
| 8 | PNUMAGENCIA | IN | NUMBER |
| 9 | PNUMCHEQUE | IN | NUMBER |
| 10 | PNUMCONTACORRENTE | IN | NUMBER |
| 11 | PDTCXMOTHHMMSS | IN | DATE |
| 12 | PHORAFECHA | IN | NUMBER |
| 13 | PMINUTOFECHA | IN | NUMBER |
| 14 | PCODFUNCCCXMOT | IN | NUMBER |
| 15 | POPERACAO | IN | NUMBER |

#### `PKG_CANCELARDESDOBRAMENTO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
