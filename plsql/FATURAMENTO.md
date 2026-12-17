# ⚙️ PACKAGE: FATURAMENTO

**Tabelas `PC*` referenciadas:** [PCAPLICVERBAI](../PCAPLICVERBAI.md), [PCATIVI](../PCATIVI.md), [PCAUTORI](../PCAUTORI.md), [PCAUXCAMPANHACUMULATIVAPROD](../PCAUXCAMPANHACUMULATIVAPROD.md), [PCAUXVERBACUMULATIVAPROD](../PCAUXVERBACUMULATIVAPROD.md), [PCCAIXA](../PCCAIXA.md), [PCCARREG](../PCCARREG.md), [PCCLIENT](../PCCLIENT.md), [PCCLIENTENDENT](../PCCLIENTENDENT.md), [PCCOB](../PCCOB.md), [PCCOMPLEMENTO](../PCCOMPLEMENTO.md), [PCCONSUM](../PCCONSUM.md), [PCCONTROI](../PCCONTROI.md), [PCCONTROLENUMSERIE](../PCCONTROLENUMSERIE.md), [PCDATAS](../PCDATAS.md), [PCDEPTO](../PCDEPTO.md), [PCDIASUTEIS](../PCDIASUTEIS.md), [PCDOCC](../PCDOCC.md), [PCDOCREFERENCIADO](../PCDOCREFERENCIADO.md), [PCEMBALAGEM](../PCEMBALAGEM.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCFAIXADESC](../PCFAIXADESC.md), [PCFILASUPPLI](../PCFILASUPPLI.md), [PCFILIAL](../PCFILIAL.md), [PCFORMAPGTOPEDIDO](../PCFORMAPGTOPEDIDO.md), [PCFORMPROD](../PCFORMPROD.md), [PCFORNEC](../PCFORNEC.md), [PCGERENTE](../PCGERENTE.md), [PCLANC](../PCLANC.md), [PCLANCPREFAT](../PCLANCPREFAT.md), [PCLOTE](../PCLOTE.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCMOVCOMPLEPREFAT](../PCMOVCOMPLEPREFAT.md), [PCMOVPREFAT](../PCMOVPREFAT.md), [PCMOVSELO](../PCMOVSELO.md), [PCNFBASEPREFAT](../PCNFBASEPREFAT.md), [PCNFCAN](../PCNFCAN.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCNFSAIDPREFAT](../PCNFSAIDPREFAT.md), [PCORCAVENDAC](../PCORCAVENDAC.md), [PCORCAVENDAPREST](../PCORCAVENDAPREST.md), [PCORIGEMPRECO](../PCORIGEMPRECO.md), [PCPARAMFAT](../PCPARAMFAT.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPARAMSALDO](../PCPARAMSALDO.md), [PCPEDC](../PCPEDC.md), [PCPEDCECF](../PCPEDCECF.md), [PCPEDCFVMANIF](../PCPEDCFVMANIF.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPEDISELO](../PCPEDISELO.md), [PCPLPAG](../PCPLPAG.md), [PCPOLITICADESCFINAN](../PCPOLITICADESCFINAN.md), [PCPRACA](../PCPRACA.md), [PCPREST](../PCPREST.md), [PCPRESTANTECIPADA](../PCPRESTANTECIPADA.md), [PCPRESTPREFAT](../PCPRESTPREFAT.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODUT](../PCPRODUT.md), [PCREGIAO](../PCREGIAO.md), [PCROTINAI](../PCROTINAI.md), [PCSECAO](../PCSECAO.md), [PCSUPERV](../PCSUPERV.md), [PCSUPPLICLIENTE](../PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../PCSUPPLIPARAMFAT.md), [PCTABPR](../PCTABPR.md), [PCTABPRCLI](../PCTABPRCLI.md), [PCTABTRIB](../PCTABTRIB.md), [PCTRANSFDEP](../PCTRANSFDEP.md), [PCTRANSFLOJA](../PCTRANSFLOJA.md), [PCTRANSFVIRT](../PCTRANSFVIRT.md), [PCTRANSFVIRTFAT](../PCTRANSFVIRTFAT.md), [PCTRIBNCMFILIAL](../PCTRIBNCMFILIAL.md), [PCTRIBOUTROS](../PCTRIBOUTROS.md), [PCTRIBUT](../PCTRIBUT.md), [PCUSUARI](../PCUSUARI.md), [PCVEICUL](../PCVEICUL.md), [PCVENDACONSUM](../PCVENDACONSUM.md), [PCVLFRETEAUTONOMOPESOKM](../PCVLFRETEAUTONOMOPESOKM.md)

### Comentários do Código (Oracle)

```text
Faturamento versão 38.01.5117 pacote
Guarda valores originais, antes de alguma alteraÃ§Ã£o no preÃ§o, para retulizar em aguma validaÃ§Ã£o dentro do processo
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
