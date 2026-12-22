# ⚙️ PROCEDURE: P_PC_FATU_FATURA_ORCAMENTO

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCDEPTO](../tables/core/PCDEPTO.md), [PCDOCC](../tables/outros/PCDOCC.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCGIRO](../tables/outros/PCGIRO.md), [PCLOGFATUR](../tables/vendas/PCLOGFATUR.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Obtem dados passados como parametros que sao :
Historico -------------------------------------
---------------  ---------------------------------------------------
```

### Assinaturas e Parâmetros

#### `P_PC_FATU_FATURA_ORCAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDDATAEMICAO | IN | DATE |
| 2 | PVC2EMITENTE | IN | VARCHAR2 |
| 3 | PNCAREGAMENTO | IN | NUMBER |
| 4 | PVNCODIGOCOBRANCA | IN | VARCHAR2 |
| 5 | PDDATASAIDAPRODUTO | IN | DATE |
| 6 | PDDATAENTREGAPRODUTO | IN | DATE |
| 7 | PCODMOTORISTA | IN | NUMBER |
| 8 | PCODVEICULO | IN | NUMBER |
| 9 | PVC2CODIGOFILIAL | IN | VARCHAR2 |
| 10 | PNNUMNOTAFISCAL | IN | NUMBER |
| 11 | PNNUMSELONF | IN | NUMBER |
| 12 | PVC2MENSSAGEN | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
