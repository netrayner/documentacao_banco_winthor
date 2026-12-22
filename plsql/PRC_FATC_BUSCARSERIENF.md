# ⚙️ PROCEDURE: PRC_FATC_BUSCARSERIENF

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDOCC](../tables/outros/PCDOCC.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md)

### Comentários do Código (Oracle)

```text
4 - Selecao da serie da nota fiscal
Selecao de UF
```

### Assinaturas e Parâmetros

#### `PRC_FATC_BUSCARSERIENF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIALNF | IN | VARCHAR2 |
| 2 | PNCONDVENDA | IN | NUMBER |
| 3 | PNPERCVENDA | IN | NUMBER |
| 4 | PSGERANFTIPO8 | IN | VARCHAR2 |
| 5 | VC2UF_FILIAL | IN/OUT | VARCHAR2 |
| 6 | VSNUMIDF | IN/OUT | VARCHAR2 |
| 7 | VNCODDOCNF | IN/OUT | NUMBER |
| 8 | VNALIQICMOUTRASDESP_FI | IN/OUT | NUMBER |
| 9 | VNALIQICMINTEROUTRASDESP_FI | IN/OUT | NUMBER |
| 10 | VSINDUSTRIA | IN/OUT | VARCHAR2 |
| 11 | PSMSG | IN/OUT | VARCHAR2 |
| 12 | VC2SERIE | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
