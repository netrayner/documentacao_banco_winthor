# ⚙️ PROCEDURE: P_PC_CACELA_NF

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCERTIFIC](../tables/outros/PCCERTIFIC.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCOMBOCLI](../tables/outros/PCCOMBOCLI.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTROLENUMSERIE](../tables/outros/PCCONTROLENUMSERIE.md), [PCCRECLI](../tables/outros/PCCRECLI.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCESTCLI](../tables/fiscal/PCESTCLI.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCESTROLO](../tables/fiscal/PCESTROLO.md), [PCFILAMAISNEGENVIO](../tables/outros/PCFILAMAISNEGENVIO.md), [PCFILAMAISNEGLOG](../tables/outros/PCFILAMAISNEGLOG.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCGUIASELOI](../tables/outros/PCGUIASELOI.md), [PCITEMROLO](../tables/outros/PCITEMROLO.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCPREFAT](../tables/financeiro/PCLANCPREFAT.md), [PCLOGCR](../tables/outros/PCLOGCR.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVESTCLI](../tables/fiscal/PCMOVESTCLI.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCMOVROLO](../tables/outros/PCMOVROLO.md), [PCMOVSALDORCAFORNEC](../tables/financeiro/PCMOVSALDORCAFORNEC.md), [PCMOVSELO](../tables/outros/PCMOVSELO.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFCANITEM](../tables/fiscal/PCNFCANITEM.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCORCAVENDAPREST](../tables/fiscal/PCORCAVENDAPREST.md), [PCPARAMCANCEL](../tables/outros/PCPARAMCANCEL.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCCANCECF](../tables/fiscal/PCPEDCCANCECF.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDISELO](../tables/vendas/PCPEDISELO.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTRANSFDEP](../tables/outros/PCTRANSFDEP.md), [PCTRANSFDEPDEVOL](../tables/outros/PCTRANSFDEPDEVOL.md), [PCTRANSFVIRT](../tables/vendas/PCTRANSFVIRT.md), [PCTRANSFVIRTDEV](../tables/vendas/PCTRANSFVIRTDEV.md), [PCTRANSFVIRTFAT](../tables/vendas/PCTRANSFVIRTFAT.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
PCConsum
PCFilial
PCCLIENT
PCNFSaid
Tabela PCMOV
PCPEDC
```

### Assinaturas e Parâmetros

#### `P_PC_CACELA_NF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODIGOFUNCIONARIO | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PVC2MOTIVOCANCEL | IN | VARCHAR2 |
| 4 | PVC2MENSSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
