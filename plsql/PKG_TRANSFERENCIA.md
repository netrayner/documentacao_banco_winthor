# ⚙️ PACKAGE: PKG_TRANSFERENCIA

**Tabelas `PC*` referenciadas:** [PCCIDADE](../tables/outros/PCCIDADE.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLOGALTERACAODADOS](../tables/outros/PCLOGALTERACAODADOS.md), [PCLOGTRANSFVIRTRET](../tables/vendas/PCLOGTRANSFVIRTRET.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPARAMETROWMS](../tables/estoque-wms/PCPARAMETROWMS.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCTABTRIB](../tables/outros/PCTABTRIB.md), [PCTRANSFDEP](../tables/outros/PCTRANSFDEP.md), [PCTRANSFVIRT](../tables/vendas/PCTRANSFVIRT.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
TYPE T_TRANSFERENCIA_TBL IS TABLE OF T_TRANSFERENCIA_ROW;
Variável GLOBAL do TYPE TRANSFERENCIA
```

### Assinaturas e Parâmetros

#### `PKG_TRANSFERENCIA`

*Sem parâmetros.*

#### `TRANSF_RETIRA_CDVIRTUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSVENDA | IN | NUMBER |
| 2 | P_NUMTRANSENT | IN | NUMBER |
| 3 | P_EFATURAMENTO | IN | VARCHAR2 |
| 4 | P_ECANCELAMENTO | IN | VARCHAR2 |
| 5 | P_MSG | OUT | VARCHAR2 |

#### `TRANSF_VIRTUAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSVENDA | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_CODFILIALNF | IN | VARCHAR2 |
| 4 | P_VBDESTACAIPIENTRADA | IN | PL/SQL BOOLEAN |
| 5 | P_VBDESTACAIPISAIDA | IN | PL/SQL BOOLEAN |
| 6 | P_NUMTRANSITEM | IN | NUMBER |
| 7 | P_NUMTRANSENT | OUT | NUMBER |
| 8 | P_MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
