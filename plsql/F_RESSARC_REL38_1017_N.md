# ⚙️ FUNCTION: F_RESSARC_REL38_1017_N

**Tabelas `PC*` referenciadas:** [PCFILIAL](../PCFILIAL.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCMOVSAID_SII](../PCMOVSAID_SII.md), [PCNFENT](../PCNFENT.md), [PCPRODUT](../PCPRODUT.md), [PCTABTRIBENT](../PCTABTRIBENT.md), [PCTRIBENTRADA](../PCTRIBENTRADA.md), [PCTRIBFIGURA](../PCTRIBFIGURA.md)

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
