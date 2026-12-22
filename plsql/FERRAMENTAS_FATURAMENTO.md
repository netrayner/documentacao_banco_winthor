# ⚙️ PACKAGE: FERRAMENTAS_FATURAMENTO

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCDADOSXML](../tables/fiscal/PCDADOSXML.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCGIRO](../tables/outros/PCGIRO.md), [PCLOGTRANSFNFCARREG](../tables/fiscal/PCLOGTRANSFNFCARREG.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVIMPOSTOS](../tables/fiscal/PCMOVIMPOSTOS.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCPARAMFAT](../tables/outros/PCPARAMFAT.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCTRANSFVIRT](../tables/vendas/PCTRANSFVIRT.md), [PCTRANSFVIRTDEV](../tables/vendas/PCTRANSFVIRTDEV.md), [PCTRANSFVIRTFAT](../tables/vendas/PCTRANSFVIRTFAT.md)

### Assinaturas e Parâmetros

#### `BUSCAREATUALIZARTOTAISVENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMTRANSVENDA | IN | NUMBER |
| 2 | PMENSAGEMRETORNO | OUT | VARCHAR2 |

#### `CALCULAR_VITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMTRANSVENDA | IN | NUMBER |

#### `FERRAMENTAS_FATURAMENTO`

*Sem parâmetros.*

#### `GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPARAMS | IN/OUT | PL/SQL RECORD |
| 2 | PSLINHAMSG | IN | VARCHAR2 |

#### `SINC_INFOXML_SAIDA_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMTRANSVENDA | IN | NUMBER |
| 2 | PMENSAGEMRETORNO | OUT | VARCHAR2 |

#### `TRANSF_CARREGAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMCARORIGEM | IN | NUMBER |
| 2 | PNUMCARDESTINO | IN | NUMBER |
| 3 | PMSGRETORNO | OUT | VARCHAR2 |
| 4 | PCODFUNCTRANSF | IN | NUMBER |
| 5 | PCODMOTIVO | IN | NUMBER |
| 6 | PMOTIVOTRANSF | IN | VARCHAR2 |
| 7 | PNUMPED | IN | NUMBER |
| 8 | PNUMTRANSVENDA | IN | NUMBER |

---
*Documentação gerada automaticamente.*
