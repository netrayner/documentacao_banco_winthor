# ⚙️ PROCEDURE: PRC_GERAR_PEDIDO_BRINDE_BNF

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCOBPLPAG](../tables/outros/PCCOBPLPAG.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTIPOBONIFIC](../tables/outros/PCTIPOBONIFIC.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md)

### Comentários do Código (Oracle)

```text
-------  --------------  ---------------------------------------------------
DECLARACAO DE VARIAVEIS
```

### Assinaturas e Parâmetros

#### `PRC_GERAR_PEDIDO_BRINDE_BNF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PNUMPEDREST | OUT | NUMBER |
| 3 | PMSG | OUT | VARCHAR2 |
| 4 | PCODBNF | IN | NUMBER |

---
*Documentação gerada automaticamente.*
