# ⚙️ PROCEDURE: PRC_FAT_BUSCARSERIENF

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDOCC](../tables/outros/PCDOCC.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md)

### Comentários do Código (Oracle)

```text
---------------  ------ ------------------------------------------
4 - Selecao da serie da nota fiscal
Selecao de UF
```

### Assinaturas e Parâmetros

#### `PRC_FAT_BUSCARSERIENF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIALNF | IN | VARCHAR2 |
| 2 | PNCONDVENDA | IN | NUMBER |
| 3 | PNPERCVENDA | IN | NUMBER |
| 4 | PSGERANFTIPO8 | IN | VARCHAR2 |
| 5 | VC2UF_FILIAL | IN/OUT | VARCHAR2 |
| 6 | VSNUMIDF | IN/OUT | VARCHAR2 |
| 7 | VNCODDOCNF | IN/OUT | NUMBER |
| 8 | VSINDUSTRIA | IN/OUT | VARCHAR2 |
| 9 | VNVLTARIFA | IN/OUT | NUMBER |
| 10 | VNVLMINTARIFABANC | IN/OUT | NUMBER |
| 11 | VNVLMAXTARIFABANC | IN/OUT | NUMBER |
| 12 | VSSOMATARIFABANCDUPLIC | IN/OUT | VARCHAR2 |
| 13 | PSMSG | IN/OUT | VARCHAR2 |
| 14 | VC2SERIE | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
