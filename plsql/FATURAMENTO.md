# ⚙️ PACKAGE: FATURAMENTO

**Tabelas `PC*` referenciadas:** [PCAPLICVERBAI](../tables/financeiro/PCAPLICVERBAI.md), [PCATIVI](../tables/outros/PCATIVI.md), [PCAUTORI](../tables/outros/PCAUTORI.md), [PCAUXCAMPANHACUMULATIVAPROD](../tables/vendas/PCAUXCAMPANHACUMULATIVAPROD.md), [PCAUXVERBACUMULATIVAPROD](../tables/financeiro/PCAUXVERBACUMULATIVAPROD.md), [PCCAIXA](../tables/financeiro/PCCAIXA.md), [PCCARREG](../tables/vendas/PCCARREG.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCLIENTENDENT](../tables/vendas/PCCLIENTENDENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCOMPLEMENTO](../tables/outros/PCCOMPLEMENTO.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTROI](../tables/outros/PCCONTROI.md), [PCCONTROLENUMSERIE](../tables/outros/PCCONTROLENUMSERIE.md), [PCDATAS](../tables/outros/PCDATAS.md), [PCDEPTO](../tables/core/PCDEPTO.md), [PCDIASUTEIS](../tables/outros/PCDIASUTEIS.md), [PCDOCC](../tables/outros/PCDOCC.md), [PCDOCREFERENCIADO](../tables/outros/PCDOCREFERENCIADO.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFAIXADESC](../tables/outros/PCFAIXADESC.md), [PCFILASUPPLI](../tables/outros/PCFILASUPPLI.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMAPGTOPEDIDO](../tables/vendas/PCFORMAPGTOPEDIDO.md), [PCFORMPROD](../tables/outros/PCFORMPROD.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCGERENTE](../tables/core/PCGERENTE.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCPREFAT](../tables/financeiro/PCLANCPREFAT.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../tables/outros/PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../tables/outros/PCMOVPREFAT.md), [PCMOVSELO](../tables/outros/PCMOVSELO.md), [PCNFBASEPREFAT](../tables/fiscal/PCNFBASEPREFAT.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCORCAVENDAC](../tables/vendas/PCORCAVENDAC.md), [PCORCAVENDAPREST](../tables/fiscal/PCORCAVENDAPREST.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPARAMFAT](../tables/outros/PCPARAMFAT.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPARAMSALDO](../tables/financeiro/PCPARAMSALDO.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCECF](../tables/fiscal/PCPEDCECF.md), [PCPEDCFVMANIF](../tables/vendas/PCPEDCFVMANIF.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPEDISELO](../tables/vendas/PCPEDISELO.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPOLITICADESCFINAN](../tables/outros/PCPOLITICADESCFINAN.md), [PCPRACA](../tables/core/PCPRACA.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRESTANTECIPADA](../tables/fiscal/PCPRESTANTECIPADA.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCROTINAI](../tables/outros/PCROTINAI.md), [PCSECAO](../tables/core/PCSECAO.md), [PCSUPERV](../tables/core/PCSUPERV.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../tables/outros/PCSUPPLIPARAMFAT.md), [PCTABPR](../tables/vendas/PCTABPR.md), [PCTABPRCLI](../tables/vendas/PCTABPRCLI.md), [PCTABTRIB](../tables/outros/PCTABTRIB.md), [PCTRANSFDEP](../tables/outros/PCTRANSFDEP.md), [PCTRANSFLOJA](../tables/outros/PCTRANSFLOJA.md), [PCTRANSFVIRT](../tables/vendas/PCTRANSFVIRT.md), [PCTRANSFVIRTFAT](../tables/vendas/PCTRANSFVIRTFAT.md), [PCTRIBNCMFILIAL](../tables/fiscal/PCTRIBNCMFILIAL.md), [PCTRIBOUTROS](../tables/outros/PCTRIBOUTROS.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVEICUL](../tables/core/PCVEICUL.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md), [PCVLFRETEAUTONOMOPESOKM](../tables/vendas/PCVLFRETEAUTONOMOPESOKM.md)

### Comentários do Código (Oracle)

```text
Faturamento versão 38.01.5117 pacote
Guarda valores originais, antes de alguma alteração no preço, para retulizar em aguma validação dentro do processo
```

### Assinaturas e Parâmetros

#### `ARRENDONDARDELPHI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNUMERO | IN | NUMBER |
| 2 | PNNUMPED | IN | NUMBER |

#### `CALCULARNUMPARCELAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPLPAG | IN | NUMBER |
| 2 | PNUMPED | IN | NUMBER |
| 3 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |

#### `CALCULAR_FRETE_AUTONOMO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PVLRTOTALNOTA | IN | NUMBER |
| 2 | PPESOTOTALNOTA | IN | NUMBER |
| 3 | PCODCLI | IN | NUMBER |
| 4 | PCODVEICUL | IN | NUMBER |
| 5 | PCODFILIAL | IN | VARCHAR2 |
| 6 | PCODFILIALNF | IN | VARCHAR2 |
| 7 | PVLSERVICO | OUT | NUMBER |
| 8 | PBASECALCULO | OUT | NUMBER |
| 9 | PALIQICMSRET | OUT | NUMBER |
| 10 | PVLICMSRET | OUT | NUMBER |
| 11 | PCODFISCAL | OUT | NUMBER |
| 12 | PCODMUNICIPGER | OUT | NUMBER |
| 13 | PVC2MENSAGEM | OUT | VARCHAR2 |

#### `CALCULAR_PSI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PROWID_PCPEDI | IN | VARCHAR2 |
| 2 | PORIGEM | IN | VARCHAR2 |

#### `CALCULAR_VLATEND`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |

#### `DESTACARIMPOSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PIMPOSTO | IN | NUMBER |

#### `ENCONTROUPED_TXAPENASUMANF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_NUMPED | IN | NUMBER |

#### `FATURAMENTO`

*Sem parâmetros.*

#### `FATURARPEDIDO`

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
| 13 | PVHOTASAIDAPRODUTO | IN | VARCHAR2 |

#### `F_BUSCARDESCFIN`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPROD | IN | NUMBER |
| 2 | PCODCLI | IN | NUMBER |
| 3 | PCODFILIAL | IN | VARCHAR2 |
| 4 | PNUMREGIAO | IN | NUMBER |
| 5 | PUSADESCFINANCEIRO | IN | VARCHAR2 |
| 6 | PCODPLPAG | IN | NUMBER |

#### `F_DIASUTEISCONSECUTIVOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PDTINICIAL | IN | DATE |
| 2 | PCODFILIAL | IN | VARCHAR2 |

#### `GET_COMPLEMENTO_1`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_COMPLEMENTO_2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `GET_COMPLEMENTO_3`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `IMPOSTOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PROWID_PCPEDI | IN | VARCHAR2 |
| 2 | PORIGEM | IN | VARCHAR2 |

#### `RATEAR_FRETE_OUTRASDESPESAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | PNALIQICMOUTRASDESP | IN | NUMBER |
| 3 | PNPERCICMFRETE | IN | NUMBER |
| 4 | P_MENSAGEM | OUT | VARCHAR2 |

#### `RATEIO_ITENS_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCAMPO | IN | VARCHAR2 |

#### `RETORNAR_VLSEGURO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODCLI | IN | NUMBER |
| 2 | PCODFILIAL | IN | VARCHAR2 |
| 3 | PVLTOTALNF | IN | NUMBER |

#### `RETORNA_PRAZOMEDIDO_PLPAGFIXO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPLPAG | IN | NUMBER |

#### `SET_COMPLEMENTO_1`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VALOR | IN | VARCHAR2 |

#### `SET_COMPLEMENTO_2`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VALOR | IN | VARCHAR2 |

#### `SET_COMPLEMENTO_3`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | VALOR | IN | VARCHAR2 |

#### `VERIFICAR_CRECLI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |

---
*Documentação gerada automaticamente.*
