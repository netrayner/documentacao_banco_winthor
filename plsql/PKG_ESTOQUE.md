# ⚙️ PACKAGE: PKG_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCAVULSA](../tables/outros/PCAVULSA.md), [PCBONUSC](../tables/compras/PCBONUSC.md), [PCBONUSI](../tables/compras/PCBONUSI.md), [PCCADIMPRESSAO](../tables/outros/PCCADIMPRESSAO.md), [PCCAIXA](../tables/financeiro/PCCAIXA.md), [PCCFO](../tables/outros/PCCFO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDEVAVARIAC](../tables/outros/PCDEVAVARIAC.md), [PCDEVAVARIAI](../tables/outros/PCDEVAVARIAI.md), [PCDEVFORNEC](../tables/compras/PCDEVFORNEC.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCESTANALITICOVENDA](../tables/fiscal/PCESTANALITICOVENDA.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCESTOQUEDEPOSITO](../tables/fiscal/PCESTOQUEDEPOSITO.md), [PCESTOQUEDEPOSITOPROD](../tables/fiscal/PCESTOQUEDEPOSITOPROD.md), [PCESTOQUETERCEIRO](../tables/fiscal/PCESTOQUETERCEIRO.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFILIALRETIRA](../tables/outros/PCFILIALRETIRA.md), [PCFORMPROD](../tables/outros/PCFORMPROD.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCGRUPOAVARIA](../tables/outros/PCGRUPOAVARIA.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCHISTESTLOTE](../tables/fiscal/PCHISTESTLOTE.md), [PCINVENTROT](../tables/estoque-wms/PCINVENTROT.md), [PCITEMSERVICO](../tables/outros/PCITEMSERVICO.md), [PCLOGDESBLOQUEIO](../tables/outros/PCLOGDESBLOQUEIO.md), [PCLOGPKG_ESTOQUE](../tables/fiscal/PCLOGPKG_ESTOQUE.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMENS](../tables/outros/PCMENS.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVAVARIA](../tables/outros/PCMOVAVARIA.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVESTOQUEDEPOSITO](../tables/fiscal/PCMOVESTOQUEDEPOSITO.md), [PCMOVTRANSF](../tables/outros/PCMOVTRANSF.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFEPDVSUPER](../tables/fiscal/PCNFEPDVSUPER.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCNFSAIDPREFAT](../tables/outros/PCNFSAIDPREFAT.md), [PCOPC](../tables/outros/PCOPC.md), [PCOPI](../tables/outros/PCOPI.md), [PCOPILOTE](../tables/estoque-wms/PCOPILOTE.md), [PCORDEMSERVICO](../tables/outros/PCORDEMSERVICO.md), [PCORDEMSERVICOI](../tables/outros/PCORDEMSERVICOI.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPREREQMATCONSUMOC](../tables/outros/PCPREREQMATCONSUMOC.md), [PCPREREQMATCONSUMOI](../tables/outros/PCPREREQMATCONSUMOI.md), [PCPRODAVARIA](../tables/outros/PCPRODAVARIA.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREMESSAPRODUCAO](../tables/outros/PCREMESSAPRODUCAO.md), [PCREMESSAPRODUCAOI](../tables/outros/PCREMESSAPRODUCAOI.md), [PCREQUISICAODEPOSITO](../tables/estoque-wms/PCREQUISICAODEPOSITO.md), [PCTIPOORDEMSERVICO](../tables/outros/PCTIPOORDEMSERVICO.md), [PCTRANSFDEP](../tables/outros/PCTRANSFDEP.md), [PCTRANSFDEPDEVOL](../tables/outros/PCTRANSFDEPDEVOL.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Autor      : Ilquias.Medeiros / Silvomar
Criado em  : 20/04/2015
Este parâmetro é "OBRIGATÓRIO"!
Este parâmetro "É OBRIGATÓRIO"!
Este parâmetro é "OBRIGATÓRIO" quando a operação for igual a "T" e "DESNECESSÁRIO" quando for igual a "P".
Este parâmetro é "OBRIGATÓRIO" quando o identificador "NÃO" for informado e "DESNECESSÁRIO" quando for informado o identificador.
```

### Assinaturas e Parâmetros

#### `ADMINISTRAR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | P_ENTRADA | IN/OUT | PL/SQL RECORD |

#### `BLOQUEIO_ALTERAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PNTIPO_CONTAGEM | IN | NUMBER |
| 6 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 7 | PSCODFILIAL | IN | VARCHAR2 |

#### `BLOQUEIO_ALTERAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `BLOQUEIO_BAIXAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PNCODPROD | IN | NUMBER |
| 4 | PNNUMSEQ | IN | NUMBER |
| 5 | PNQTDE | IN | NUMBER |
| 6 | PNQTAVARIA | IN | NUMBER |
| 7 | PSOPERACAO | IN | VARCHAR2 |
| 8 | PSCODOPER | IN | VARCHAR2 |
| 9 | PNCODDEVOL | IN | NUMBER |
| 10 | PSOBSERVACAO | IN | VARCHAR2 |
| 11 | PSNUMLOTE | IN | VARCHAR2 |
| 12 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 13 | PNCODPRODPRINC | IN | NUMBER |
| 14 | PSDESBLOQPRODFAMILIA | IN | VARCHAR2 |
| 15 | PNNUMBONUS | IN | PL/SQL TABLE |
| 16 | PNQTENTRADABONUS | IN | NUMBER |
| 17 | PNCODDEPOSITO | IN | NUMBER |

#### `BLOQUEIO_BAIXAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSCODOPER | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `BLOQUEIO_INCLUIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PNCODPROD | IN | NUMBER |
| 4 | PNNUMSEQ | IN | NUMBER |
| 5 | PNQTDE | IN | NUMBER |
| 6 | PNQTAVARIA | IN | NUMBER |
| 7 | PSOPERACAO | IN | VARCHAR2 |
| 8 | PSCODOPER | IN | VARCHAR2 |
| 9 | PNCODDEVOL | IN | NUMBER |
| 10 | PSOBSERVACAO | IN | VARCHAR2 |
| 11 | PSNUMLOTE | IN | VARCHAR2 |
| 12 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 13 | PNCODDEPOSITO | IN | NUMBER |

#### `BLOQUEIO_INCLUIR_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PNCODPROD | IN | NUMBER |
| 4 | PSNUMLOTE | IN | VARCHAR2 |
| 5 | PNNUMSEQ | IN | NUMBER |
| 6 | PNNUMDIAS | IN | NUMBER |
| 7 | PNQTDE | IN | NUMBER |
| 8 | PNQTAVARIA | IN | NUMBER |
| 9 | PSOPERACAO | IN | VARCHAR2 |
| 10 | PSCODOPER | IN | VARCHAR2 |
| 11 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `BLOQUEIO_INCLUIR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSCODOPER | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_ENTRADA_BENEFIC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_MOVIMENTACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSENT | IN | NUMBER |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_MOVIMENTACAO_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSENT | IN | NUMBER |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PNCODPROD | IN | NUMBER |
| 4 | PSAPENAS_QTEST_QTESTGER | IN | VARCHAR2 |
| 5 | PSECANCELAMENTO | IN | VARCHAR2 |
| 6 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `COMPRAS_SAIDA_BENEFIC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `DEPOSITO_POPULAR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODFUNCLANC | IN | NUMBER |
| 3 | PBCOMMIT | IN | PL/SQL BOOLEAN |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 5 | PNCODPROD | IN | NUMBER |

#### `DEPOSITO_TRANSFERENCIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODREQUISICAO | IN | NUMBER |
| 2 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `DEP_CANCELAR_REQUISICAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VNCODREQUISICAO | IN | NUMBER |
| 2 | VNMOTIVO | IN | VARCHAR2 |
| 3 | VNCODFUNC_CANCEL | IN | NUMBER |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PSPROCESSO | IN | VARCHAR2 |
| 4 | PDDATA | IN | DATE |
| 5 | PCOMGREATEST | IN | VARCHAR2 |
| 6 | PNQTDE_REDUZIR | IN | NUMBER |

#### `ESTOQUE_DISPONIVEL_BLOQUEADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL_CB`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL_DEPOSITO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PNCODDEPOSITO | IN | NUMBER |
| 4 | PSPROCESSO | IN | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL_DEP_BLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PSCODDEPOSITO | IN | NUMBER |

#### `ESTOQUE_DISPONIVEL_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PSPROCESSO | IN | VARCHAR2 |
| 5 | PDDATA | IN | DATE |

#### `ESTOQUE_DISPONIVEL_LOTE_BLOQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODFILIAL | IN | VARCHAR2 |
| 3 | PSNUMLOTE | IN | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL_LOTE_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PSPROCESSO | IN | VARCHAR2 |

#### `ESTOQUE_DISPONIVEL_RETIRA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSCODAUXILIAR | IN | NUMBER |
| 3 | PSCODFILIAL | IN | VARCHAR2 |

#### `FILIAL_ESTOQUE_GERENCIAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PNNUMSEQ | IN | NUMBER |
| 3 | PSOPERACAO | IN | VARCHAR2 |
| 4 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 5 | PSDESBLOQUEIO_BONUS | IN | VARCHAR2 |

#### `FRENTELOJA_ATUALIZAR_PCEST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNQTDE | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 6 | PNIDENTIFICADOR | IN | VARCHAR2 |

#### `INDUSTRIA_DESBLOQUEAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMREMESSA | IN | NUMBER |
| 2 | PSCANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `INDUSTRIA_DEVOLUCAO_AVULSA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMTRANSAVULSA | IN | NUMBER |
| 2 | PNNUMOP | IN | NUMBER |
| 3 | PSCODFILIAL | IN | VARCHAR2 |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSCANCELAMENTO | IN | VARCHAR2 |
| 6 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `LOGISTICA_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `LOGISTICA_ENTRADA_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `LOGISTICA_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `LOGISTICA_SAIDA_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `MOVIMENTACAO_BENEFICIAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSENT | IN | NUMBER |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |

#### `MOVIMENTACAO_BENEFIC_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSENT | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |

#### `MOVIMENTACAO_BENEFIC_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSVENDA | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |

#### `ORIGEM_TRANSFERENCIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNNUMTRANSTRANSF | IN | NUMBER |

#### `PENDENTE_ALTERAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PENDENTE_ALTERAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PENDENTE_BAIXAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PENDENTE_BAIXAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PENDENTE_INCLUIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PBPEDIDO | IN | PL/SQL BOOLEAN |
| 5 | PSOPERACAO | IN | VARCHAR2 |
| 6 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PENDENTE_INCLUIR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PKG_ESTOQUE`

*Sem parâmetros.*

#### `PODE_FATURAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |

#### `PRIV_COMPRAS_TERCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNCODPROD | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PNNUMTRANSACAO | IN | NUMBER |
| 4 | PNCODFORNEC | IN | NUMBER |
| 5 | PSCNPJ | IN | VARCHAR2 |
| 6 | PSCODFISCAL | IN | NUMBER |
| 7 | PNQTDE | IN | NUMBER |
| 8 | PSCODFILIAL | IN | VARCHAR2 |
| 9 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `PRIV_CONS_MOV_ANTERIORES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PNNUMTRANSENT | IN | NUMBER |
| 4 | PNCODPROD | IN | NUMBER |
| 5 | PNNUMSEQ | IN | NUMBER |
| 6 | PSPROCESSO | IN | VARCHAR2 |

#### `PRIV_CONS_OP_ANTERIORES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |

#### `PRIV_CONS_PEDIDOS_ANTERIORES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |

#### `RESERVA_ALTERAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 6 | PNCODFUNC | IN | NUMBER |

#### `RESERVA_ALTERAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `RESERVA_ALTERAR_RF`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PNQTD | IN | NUMBER |
| 5 | PNQTPECAS | IN | NUMBER |
| 6 | PNQTCX | IN | NUMBER |
| 7 | PNQTDIFPESO | IN | NUMBER |
| 8 | PSOPERACAO | IN | VARCHAR2 |
| 9 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `RESERVA_BAIXAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PSOPERACAO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `RESERVA_BAIXAR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `RESERVA_INCLUIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |
| 4 | PBPEDIDO | IN | PL/SQL BOOLEAN |
| 5 | PSOPERACAO | IN | VARCHAR2 |
| 6 | PSMSG_RETORNO | OUT | VARCHAR2 |
| 7 | PNCODFUNC | IN | NUMBER |

#### `RESERVA_INCLUIR_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | VARCHAR2 |
| 2 | PSOPERACAO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VALIDA_CODFILIAL_CEFAT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNIDENTIFICADOR | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNNUMSEQ | IN | NUMBER |

#### `VENDAS_ENTRADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VENDAS_ENTRADA_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSAPENAS_QTEST_QTESTGER | IN | VARCHAR2 |
| 4 | PSECANCELAMENTO | IN | VARCHAR2 |
| 5 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VENDAS_MOVIMENTACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSENT | IN | NUMBER |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VENDAS_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PSECANCELAMENTO | IN | VARCHAR2 |
| 3 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VENDAS_SAIDA_PROD`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMTRANSACAO | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSECANCELAMENTO | IN | VARCHAR2 |
| 4 | PSMSG_RETORNO | OUT | VARCHAR2 |

#### `VERSAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
