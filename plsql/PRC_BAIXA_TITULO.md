# ⚙️ PROCEDURE: PRC_BAIXA_TITULO

**Tabelas `PC*` referenciadas:** [PCBANCO](../PCBANCO.md), [PCCONSUM](../PCCONSUM.md), [PCESTCR](../PCESTCR.md), [PCFILASUPPLI](../PCFILASUPPLI.md), [PCLANC](../PCLANC.md), [PCMOVCR](../PCMOVCR.md), [PCPREST](../PCPREST.md), [PCSUPPLICONTAGERENCIAL](../PCSUPPLICONTAGERENCIAL.md)

### Comentários do Código (Oracle)

```text
VARIAVEIS DE ARMAZENAMENTO TEMPORARIO
```

### Assinaturas e Parâmetros

#### `PRC_BAIXA_TITULO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PFTIPOEVENTO | IN | VARCHAR2 |
| 2 | PFTIPOBORDERO | IN | VARCHAR2 |
| 3 | PFNUMTRANSSUPPLI | IN | NUMBER |
| 4 | PSPREST | IN | VARCHAR2 |
| 5 | PFNUMBANCO | IN | NUMBER |
| 6 | PFAGENCIA | IN | VARCHAR2 |
| 7 | PFCONTA | IN | VARCHAR2 |
| 8 | PFVALORPAGO | IN | NUMBER |
| 9 | PFVALORDESCONTO | IN | NUMBER |
| 10 | PDDATAPAGAMENTO | IN | DATE |
| 11 | PFNUMTRANS | IN | NUMBER |

---
*Documentação gerada automaticamente.*
