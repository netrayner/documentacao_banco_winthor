# ⚙️ PROCEDURE: PRC_FATC_BUSCARDADOSAUXILIARES

**Tabelas `PC*` referenciadas:** [PCCAIXA](../tables/financeiro/PCCAIXA.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRACA](../tables/core/PCPRACA.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Recupera os dados do RCA
```

### Assinaturas e Parâmetros

#### `PRC_FATC_BUSCARDADOSAUXILIARES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNNUMPED | IN | NUMBER |
| 2 | VSBOLETO | IN/OUT | VARCHAR2 |
| 3 | VNCODSUPERVISOR | IN/OUT | NUMBER |
| 4 | VNNUMREGIAO | IN/OUT | NUMBER |
| 5 | PSMSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
