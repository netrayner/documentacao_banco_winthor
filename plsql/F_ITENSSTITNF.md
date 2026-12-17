# ⚙️ FUNCTION: F_ITENSSTITNF

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCDADOSGENERICOS](../PCDADOSGENERICOS.md), [PCFILIAL](../PCFILIAL.md), [PCFORNEC](../PCFORNEC.md), [PCHISTEST](../PCHISTEST.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFENT](../PCNFENT.md), [PCPRODUT](../PCPRODUT.md)

### Comentários do Código (Oracle)

```text
DECLARES
```

### Assinaturas e Parâmetros

#### `F_ITENSSTITNF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTESTOQUE | IN | DATE |
| 3 | PDATAINICIAL | IN | DATE |
| 4 | PDATAFINAL | IN | DATE |
| 5 | PROTINA | IN | VARCHAR2 |
| 6 | PCONSIDQTDTOTALULTENTRADA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
