# ⚙️ PROCEDURE: PRC_GERARPEDIDORESTRICAOTRANSP

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCONSUM](../PCCONSUM.md), [PCEST](../PCEST.md), [PCLOGALTERACAODADOS](../PCLOGALTERACAODADOS.md), [PCORIGEMPRECO](../PCORIGEMPRECO.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDC](../PCPEDC.md), [PCPEDCVCTO](../PCPEDCVCTO.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPEDIPCPEDIFV](../PCPEDIPCPEDIFV.md), [PCPRODUT](../PCPRODUT.md), [PCTRIBUT](../PCTRIBUT.md), [PCUSUARI](../PCUSUARI.md), [PCVENDACONSUM](../PCVENDACONSUM.md)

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
