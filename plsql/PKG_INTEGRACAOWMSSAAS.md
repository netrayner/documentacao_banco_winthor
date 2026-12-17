# ⚙️ PACKAGE: PKG_INTEGRACAOWMSSAAS

**Tabelas `PC*` referenciadas:** [PCATIVI](../PCATIVI.md), [PCCARREG](../PCCARREG.md), [PCCATEGORIA](../PCCATEGORIA.md), [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCCORTE](../PCCORTE.md), [PCCORTEI](../PCCORTEI.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCINTEGRACAOWMSSAAS](../PCINTEGRACAOWMSSAAS.md), [PCINTEGRACAOWMSSAASITEM](../PCINTEGRACAOWMSSAASITEM.md), [PCLANC](../PCLANC.md), [PCLOGINTEGRACOESWMSSAAS](../PCLOGINTEGRACOESWMSSAAS.md), [PCLOTE](../PCLOTE.md), [PCMAPEAMENTOTIPOESTOQUEWMSSAAS](../PCMAPEAMENTOTIPOESTOQUEWMSSAAS.md), [PCMOV](../PCMOV.md), [PCMOVAVARIA](../PCMOVAVARIA.md), [PCMOVESTOQUEWMSSAAS](../PCMOVESTOQUEWMSSAAS.md), [PCNFCANITEM](../PCNFCANITEM.md), [PCNFSAID](../PCNFSAID.md), [PCPARAMINTEGRACAOWMSSAAS](../PCPARAMINTEGRACAOWMSSAAS.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODUT](../PCPRODUT.md)

### Assinaturas e Parâmetros

#### `CANCELAR_SEPARACAO_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |

#### `EFETUAR_AJUSTE_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PQUANTIDADE | IN | NUMBER |
| 4 | PTIPO | IN | VARCHAR2 |
| 5 | PVALIDADE | IN | VARCHAR2 |
| 6 | PNUMLOTE | IN | VARCHAR2 |

#### `EFETUAR_MOV_POR_TIPO_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PQUANTIDADE | IN | NUMBER |
| 4 | PNUMLOTE | IN | VARCHAR2 |
| 5 | PTIPO_ESTOQUE_ORIGEM | IN | VARCHAR2 |
| 6 | PTIPO_ESTOQUE_DESTINO | IN | VARCHAR2 |

#### `EFETUAR_TROCA_ESTOQUE_AVARIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PQUANTIDADE | IN | NUMBER |
| 4 | PTIPO | IN | VARCHAR2 |
| 5 | PNUMLOTE | IN | VARCHAR2 |

#### `ENVIARDOCFILAINTEGRACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMDOCWINTHOR | IN | NUMBER |
| 3 | PNUMDOCSAAS | IN | NUMBER |
| 4 | PTIPOINTEGRACAO | IN | VARCHAR2 |
| 5 | PTIPODOCWINTHOR | IN | VARCHAR2 |
| 6 | PTIPOGERACAODOC | IN | VARCHAR2 |
| 7 | PLIBERADOPARAINTEGRACAO | IN | VARCHAR2 |

#### `ENVIARDOCFILAINTEGRACAOITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMDOCWMSSAAS | IN | NUMBER |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PQTORIG | IN | NUMBER |
| 4 | PQT | IN | NUMBER |
| 5 | PNUMSEQ | IN | NUMBER |

#### `FINALIZARSEPARACAOITEMFILA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMDOCWMSSAAS | IN | NUMBER |
| 3 | PCODPROD | IN | NUMBER |
| 4 | PNUMSEQ | IN | NUMBER |
| 5 | PQTSEPARADA | IN | NUMBER |
| 6 | PNUMLOTE | IN | VARCHAR2 |

#### `FINALIZARSEPARACAOPEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMPED | IN | NUMBER |
| 3 | PVOLUME | IN | NUMBER |

#### `GERAR_PENDENCIA_MOV_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PCODOPER | IN | VARCHAR2 |
| 4 | PQUANTIDADE | IN | NUMBER |
| 5 | PORIGEM | IN | VARCHAR2 |
| 6 | PNUMLOTE | IN | VARCHAR2 |
| 7 | PVALIDADE | IN | VARCHAR2 |

#### `GET_VALIDADE_MINIMA_PRODUTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODPROD | IN | NUMBER |

#### `GRAVAR_LOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPATCH | IN | VARCHAR2 |
| 2 | PTIPO | IN | VARCHAR2 |
| 3 | PBODY | IN | VARCHAR2 |
| 3 | PDESCRICAO | IN | VARCHAR2 |
| 4 | PBODY | IN | VARCHAR2 |
| 5 | PIDENTIFICADOR | IN | VARCHAR2 |

#### `HORARIO_VALIDO_PARA_INTEGRACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PCODFILIAL | IN | VARCHAR2 |

#### `INATIVAR_INTEGRACAO_DOC_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMDOC | IN | NUMBER |
| 3 | PTIPODOCUMENTO | IN | VARCHAR2 |

#### `INTEGRARDOCMANUALMENTEWMSSAAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMDOCWINTHOR | IN | NUMBER |
| 3 | PTIPOINTEGRACAO | IN | VARCHAR2 |
| 4 | PTIPODOCWINTHOR | IN | VARCHAR2 |

#### `PKG_INTEGRACAOWMSSAAS`

*Sem parâmetros.*

#### `PROCESSAR_CORTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMPED | IN | NUMBER |

#### `SEPERAR_ITEM_PEDIDO_POR_LOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMPED | IN | NUMBER |
| 3 | PCODPROD | IN | NUMBER |
| 4 | PNUMSEQ | IN | NUMBER |
| 5 | PQUANTIDADESEP | IN | NUMBER |
| 6 | PNUMLOTE | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
