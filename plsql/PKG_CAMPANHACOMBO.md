# ⚙️ PACKAGE: PKG_CAMPANHACOMBO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOMBOCLI](../tables/outros/PCCOMBOCLI.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDESCONTOC](../tables/vendas/PCDESCONTOC.md), [PCDESCONTOCATEGORIA](../tables/vendas/PCDESCONTOCATEGORIA.md), [PCDESCONTOCPRODRELAC](../tables/financeiro/PCDESCONTOCPRODRELAC.md), [PCDESCONTOI](../tables/vendas/PCDESCONTOI.md), [PCDESCONTORESTRICAO](../tables/fiscal/PCDESCONTORESTRICAO.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCGRUPOCOMBOCLIC](../tables/outros/PCGRUPOCOMBOCLIC.md), [PCGRUPOCOMBOCLII](../tables/outros/PCGRUPOCOMBOCLII.md), [PCGRUPOSCAMPANHAC](../tables/vendas/PCGRUPOSCAMPANHAC.md), [PCGRUPOSCAMPANHAI](../tables/vendas/PCGRUPOSCAMPANHAI.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREDECLIENTE](../tables/financeiro/PCREDECLIENTE.md)

### Assinaturas e Parâmetros

#### `BUSCACAMPANHADESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PCODCLI | IN | NUMBER |
| 4 | PNUMPED | IN | NUMBER |
| 5 | PCODAUXILIAR | IN | NUMBER |
| 6 | PINCLUSAOCOMBO | IN | VARCHAR2 |
| 7 | PCODCOMBO | IN/OUT | NUMBER |
| 8 | PCODCAMPANHA | IN/OUT | NUMBER |

#### `BUSCADESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPROD | IN | NUMBER |
| 3 | PCODCLI | IN | NUMBER |
| 4 | PNUMPED | IN | NUMBER |
| 5 | PCODAUXILIAR | IN | NUMBER |
| 6 | PINCLUSAOCOMBO | IN | VARCHAR2 |
| 7 | PCODCOMBO | IN | NUMBER |

#### `BUSCAFAIXAEMBALAGEMUNICASQP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODCOMBO | IN | NUMBER |
| 3 | PCODFILIAL | IN | VARCHAR2 |
| 4 | PCODPROD_ITEMPED | IN | NUMBER |
| 5 | PCODAUXILIAR_ITEMPED | IN | NUMBER |
| 6 | PUNIDADE_ITEMPED | IN | VARCHAR2 |
| 7 | PCODIGO_DADOSFAIXA | IN | NUMBER |
| 8 | PSEQ_DADOSFAIXA | IN | NUMBER |
| 9 | PTIPO_DADOSFAIXA | IN | VARCHAR2 |
| 10 | PTIPOVALOR_DADOSFAIXA | IN | NUMBER |
| 11 | PUNIDADE_EMBALAGEM_DADOSFAIXA | IN | VARCHAR2 |
| 12 | P_MENSAGEM | OUT | VARCHAR2 |

#### `BUSCAITENSFAIXASQP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODCOMBO | IN | NUMBER |
| 3 | PCODFILIAL | IN | VARCHAR2 |
| 4 | PCODFAIXA | IN | NUMBER |
| 5 | PTIPOCAMPANHA | IN | VARCHAR2 |
| 6 | PMSG | OUT | VARCHAR2 |

#### `INSERIRCOMBOCLI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMPED | IN | VARCHAR2 |
| 3 | PCODPROD | IN | NUMBER |
| 4 | PCODCLI | IN | NUMBER |
| 5 | PPERDESC | IN | NUMBER |
| 6 | PCODCOMBO | IN | NUMBER |
| 7 | PCODGRUPOCOMBO | IN | NUMBER |
| 8 | PNUMSEQ | IN | NUMBER |
| 9 | PQT | IN | NUMBER |
| 10 | PCODAUXILIAR | IN | NUMBER |

#### `PKG_CAMPANHACOMBO`

*Sem parâmetros.*

#### `VERIFICACAMPANHASDESCONTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_NUMPED | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_NUMREGIAO | IN | NUMBER |
| 4 | P_CODCLI | IN | NUMBER |
| 5 | P_CODATIV | IN | NUMBER |
| 6 | P_CODUSUR | IN | NUMBER |
| 7 | P_CODSUPERVISOR | IN | NUMBER |
| 8 | P_CODDISTRIB | IN | VARCHAR2 |
| 9 | P_CODCOMBO | IN | NUMBER |
| 10 | P_MENSAGEM | OUT | VARCHAR2 |
| 11 | P_CODPLPAG | IN | NUMBER |

---
*Documentação gerada automaticamente.*
