# ⚙️ PROCEDURE: PRC_FAT_BUSCARDADOSAUXILIARES

**Tabelas `PC*` referenciadas:** [PCCOB](../tables/core/PCCOB.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRACA](../tables/core/PCPRACA.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Recupera os dados do RCA
Recupera o num. da regiao
```

### Assinaturas e Parâmetros

#### `PRC_FAT_BUSCARDADOSAUXILIARES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNNUMPED | IN | NUMBER |
| 2 | VSBOLETO | IN/OUT | VARCHAR2 |
| 3 | VNCODSUPERVISOR | IN/OUT | NUMBER |
| 4 | VNNUMREGIAO | IN/OUT | NUMBER |
| 5 | PSMSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
