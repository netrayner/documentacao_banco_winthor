# ⚙️ PROCEDURE: PRC_FAT_DEFINIR_CODFISCAL_NF

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
Historico -----------------------------------------------------------
---------------   ----------------------------------------------------------------------
```

### Assinaturas e Parâmetros

#### `PRC_FAT_DEFINIR_CODFISCAL_NF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCCODFILIALNF | IN | VARCHAR2 |
| 2 | VC2UF_CLIENTE | IN | VARCHAR2 |
| 3 | VC2TIPOPESSOA | IN | VARCHAR2 |
| 4 | VC2TIPOMERC | IN | VARCHAR2 |
| 5 | VNCONDVENDA | IN | NUMBER |
| 6 | VSCODCOB | IN | VARCHAR2 |
| 7 | VNCODFISCAL_NF | OUT | NUMBER |

---
*Documentação gerada automaticamente.*
