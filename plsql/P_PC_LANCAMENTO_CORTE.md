# ⚙️ PROCEDURE: P_PC_LANCAMENTO_CORTE

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCARREGI](../tables/vendas/PCCARREGI.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCORTE](../tables/outros/PCCORTE.md), [PCCORTEI](../tables/outros/PCCORTEI.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCDISTRIB](../tables/fiscal/PCDISTRIB.md), [PCEMPR](../tables/core/PCEMPR.md), [PCENDERECO](../tables/estoque-wms/PCENDERECO.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMENS](../tables/outros/PCMENS.md), [PCMOVEND](../tables/estoque-wms/PCMOVEND.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFCANITEM](../tables/fiscal/PCNFCANITEM.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
---------------  --------------------------------------------------
```

### Assinaturas e Parâmetros

#### `P_PC_LANCAMENTO_CORTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDDATACORTE | IN | DATE |
| 2 | PVC2EMITENTE | IN | VARCHAR2 |
| 3 | PNNUMEROCARRO | IN | NUMBER |
| 4 | PNCODIGOPRODUTO | IN | NUMBER |
| 5 | PNQTSEPARADA | IN | NUMBER |
| 6 | PVC2MENSSAGEM | OUT | VARCHAR2 |
| 7 | PVMOTIVO | IN | VARCHAR2 |
| 8 | PNSEQUENCIAITEM | IN | NUMBER |

---
*Documentação gerada automaticamente.*
