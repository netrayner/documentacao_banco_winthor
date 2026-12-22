# ⚙️ PACKAGE: PKG_CONTROLE_PCLANC

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDESPESAIMPCE](../tables/financeiro/PCDESPESAIMPCE.md), [PCESTCR](../tables/fiscal/PCESTCR.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLANCTEMP](../tables/fiscal/PCLANCTEMP.md), [PCMOVCR](../tables/financeiro/PCMOVCR.md), [PCMOVCRFOR](../tables/financeiro/PCMOVCRFOR.md), [PCPRESTACAOCONTADETALHE](../tables/fiscal/PCPRESTACAOCONTADETALHE.md), [PCVERBA](../tables/financeiro/PCVERBA.md)

### Assinaturas e Parâmetros

#### `BAIXAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 2 | PSHISTORICO | IN | VARCHAR2 |
| 3 | PSNOMEFUNCIONARIO | IN | VARCHAR2 |
| 4 | PNNUMERARIO | IN | NUMBER |
| 5 | PNNUMBANCO | IN | NUMBER |
| 6 | PSMOEDA | IN | VARCHAR2 |
| 7 | PNCODFUNCIONARIO | IN | NUMBER |
| 8 | PNCODROTINA | IN | NUMBER |
| 9 | PNNUMTRANS | IN | NUMBER |
| 10 | PNNUMNOTA | IN | NUMBER |
| 11 | PNNUMCARR | IN | NUMBER |
| 12 | PNCODCONTA | IN | NUMBER |
| 13 | PNCODPROJETO | IN | NUMBER |
| 14 | PSMENSAGEM | OUT | VARCHAR2 |
| 15 | PDDTCOMPENSACAO | IN | DATE |
| 16 | PSNUMNOTASERVICO | IN | VARCHAR2 |

#### `ESTORNAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 2 | PSHISTORICO | IN | VARCHAR2 |
| 3 | PNNUMERARIO | IN | NUMBER |
| 4 | PNNUMBANCO | IN | NUMBER |
| 5 | PSMOEDA | IN | VARCHAR2 |
| 6 | PNNUMTRANS | IN | NUMBER |
| 7 | PNCODFUNCIONARIO | IN | NUMBER |
| 8 | PNCODROTINA | IN | NUMBER |
| 9 | PSMENSAGEM | OUT | VARCHAR2 |

#### `ESTORNAR_ITEM_BORDERO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 2 | PSHISTORICO | IN | VARCHAR2 |
| 3 | PNNUMERARIO | IN | NUMBER |
| 4 | PNNUMBANCO | IN | NUMBER |
| 5 | PSMOEDA | IN | VARCHAR2 |
| 6 | PNNUMTRANS | IN | NUMBER |
| 7 | PNCODFUNCIONARIO | IN | NUMBER |
| 8 | PNCODROTINA | IN | NUMBER |
| 9 | PNRECNUM | IN | NUMBER |
| 10 | PSMENSAGEM | OUT | VARCHAR2 |

#### `ESTRONAR_DESCONTO_DEVOLUCAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 2 | PSHISTORICO | IN | VARCHAR2 |
| 3 | PNNUMERARIO | IN | NUMBER |
| 4 | PNNUMBANCO | IN | NUMBER |
| 5 | PSMOEDA | IN | VARCHAR2 |
| 6 | PNNUMTRANS | IN | NUMBER |
| 7 | PNCODFUNCIONARIO | IN | NUMBER |
| 8 | PNCODROTINA | IN | NUMBER |
| 9 | PNRECNUM | IN | NUMBER |
| 10 | PSMENSAGEM | OUT | VARCHAR2 |

#### `ESTRONAR_ITEM_DESC_DEV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 2 | PSHISTORICO | IN | VARCHAR2 |
| 3 | PNNUMERARIO | IN | NUMBER |
| 4 | PNNUMBANCO | IN | NUMBER |
| 5 | PSMOEDA | IN | VARCHAR2 |
| 6 | PNNUMTRANS | IN | NUMBER |
| 7 | PNCODFUNCIONARIO | IN | NUMBER |
| 8 | PNCODROTINA | IN | NUMBER |
| 9 | PNRECNUM | IN | NUMBER |
| 10 | PSMENSAGEM | OUT | VARCHAR2 |

#### `GERAR_RECNUM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |

#### `LANCAMENTOS_ADICIONAIS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSHISTORICO | IN | VARCHAR2 |
| 2 | PNRECNUM | IN | NUMBER |
| 3 | PNVALOR | IN | NUMBER |
| 4 | PNCODCONTA | IN | NUMBER |

#### `LANCAR_CONTRAPARTIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNRECNUM | IN | NUMBER |
| 2 | PNNUMTRANS | IN | NUMBER |
| 3 | PNNUMERARIO | IN | NUMBER |
| 4 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 5 | PNCODFUNCIONARIO | IN | NUMBER |

#### `LANCAR_NOVAPCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNRECNUM | IN | NUMBER |
| 2 | PNNUMERARIO | IN | NUMBER |
| 3 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 4 | PNCODFUNCIONARIO | IN | NUMBER |

#### `NOVA_PCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNRECNUM | IN | NUMBER |
| 2 | PNTIPO | IN | VARCHAR2 |
| 3 | PNNUMTRANS | IN | NUMBER |
| 4 | PNNUMERARIO | IN | NUMBER |
| 5 | PSFORMAPAGAMENTO | IN | VARCHAR2 |
| 6 | PNCODFUNCIONARIO | IN | NUMBER |

#### `OBTER_SALDO_PCESTCR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNNUMBANCO | IN | NUMBER |
| 2 | PSCODMOEDA | IN | VARCHAR2 |
| 3 | PNVALOR | IN | NUMBER |

#### `PKG_CONTROLE_PCLANC`

*Sem parâmetros.*

#### `VALOR_DEVOLUCAO_VERBA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNRECNUM | IN | NUMBER |
| 2 | PNNUMBANCO | IN | NUMBER |

---
*Documentação gerada automaticamente.*
