# ⚙️ PROCEDURE: PRC_GERARPEDIDORESTRICAOTRANSP

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCLOGALTERACAODADOS](../tables/outros/PCLOGALTERACAODADOS.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCVCTO](../tables/vendas/PCPEDCVCTO.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPEDIPCPEDIFV](../tables/vendas/PCPEDIPCPEDIFV.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md)

### Comentários do Código (Oracle)

```text
--------------  ----------------------------------------------------------
DECLARACAO DE VARIAVEIS
Variável para totalizar os itens refrigerados
```

### Assinaturas e Parâmetros

#### `PRC_GERARPEDIDORESTRICAOTRANSP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PNUMPEDREST | OUT | NUMBER |
| 3 | PMSG | OUT | VARCHAR2 |
| 4 | P_NUM_PEDIDO | IN | NUMBER |
| 5 | P_NUM_PEDIDO_RESF | IN | NUMBER |

---
*Documentação gerada automaticamente.*
