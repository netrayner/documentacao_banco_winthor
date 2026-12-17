# ⚙️ PROCEDURE: PRC_FATC_BUSCARDADOSAUXILIARES

**Tabelas `PC*` referenciadas:** [PCCAIXA](../PCCAIXA.md), [PCCOB](../PCCOB.md), [PCCONSUM](../PCCONSUM.md), [PCPEDC](../PCPEDC.md), [PCPRACA](../PCPRACA.md), [PCREGIAO](../PCREGIAO.md), [PCTABPRCLI](../PCTABPRCLI.md), [PCUSUARI](../PCUSUARI.md)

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
