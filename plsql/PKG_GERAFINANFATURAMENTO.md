# ⚙️ PACKAGE: PKG_GERAFINANFATURAMENTO

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCDATAS](../tables/outros/PCDATAS.md), [PCDEPTO](../tables/core/PCDEPTO.md), [PCDIASEMANAPAGCLI](../tables/outros/PCDIASEMANAPAGCLI.md), [PCDIASPLPAGCLI](../tables/outros/PCDIASPLPAGCLI.md), [PCDIASUTEIS](../tables/outros/PCDIASUTEIS.md), [PCDOCC](../tables/outros/PCDOCC.md), [PCFILASUPPLI](../tables/outros/PCFILASUPPLI.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMAPGTOPEDIDO](../tables/vendas/PCFORMAPGTOPEDIDO.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCGRUPOSCAMPANHAI](../tables/vendas/PCGRUPOSCAMPANHAI.md), [PCLANCPREFAT](../tables/financeiro/PCLANCPREFAT.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCORCAVENDAPREST](../tables/fiscal/PCORCAVENDAPREST.md), [PCPARAMFAT](../tables/outros/PCPARAMFAT.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCVCTO](../tables/vendas/PCPEDCVCTO.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPLPAGPARCELAS](../tables/outros/PCPLPAGPARCELAS.md), [PCPOLITICADESCFINAN](../tables/outros/PCPOLITICADESCFINAN.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPRAZOADICIONAL](../tables/outros/PCPRAZOADICIONAL.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRESTANTECIPADA](../tables/fiscal/PCPRESTANTECIPADA.md), [PCPRESTECF](../tables/fiscal/PCPRESTECF.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCSECAO](../tables/core/PCSECAO.md), [PCSUPERV](../tables/core/PCSUPERV.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../tables/outros/PCSUPPLIPARAMFAT.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Parametrização de parcelamento de ST por cliente
```

### Assinaturas e Parâmetros

#### `F_OBTER_DADOSPAGDIGITAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODCOB | IN | VARCHAR2 |

#### `GERARFINANCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | PN_NUMTRANSVENDA | IN | NUMBER |
| 2 | P_CAB | IN | PL/SQL RECORD |
| 3 | VRPARAMETROS | IN | PL/SQL RECORD |
| 4 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |
| 5 | PVC2EMITENTE | IN | VARCHAR2 |
| 6 | VSRATEIO_NOFINANCEIRO | IN | VARCHAR2 |

#### `GERARFINANMULTCOB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL RECORD |
| 1 | CAB | IN | PL/SQL RECORD |
| 2 | VRPARAMETROS | IN | PL/SQL RECORD |
| 3 | PVC2EMITENTE | IN | VARCHAR2 |

#### `PKG_GERAFINANFATURAMENTO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
