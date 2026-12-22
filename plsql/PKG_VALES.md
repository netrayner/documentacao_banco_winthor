# ⚙️ PACKAGE: PKG_VALES

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCONTA](../tables/financeiro/PCCONTA.md), [PCCORREN](../tables/outros/PCCORREN.md), [PCEMPR](../tables/core/PCEMPR.md), [PCESTCR](../tables/fiscal/PCESTCR.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLIB](../tables/outros/PCLIB.md), [PCMOVCR](../tables/financeiro/PCMOVCR.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
MODIFICATION HISTORY
Person      Date    Comments
WATSON     09/01/2012 - CRIAÇÃO DA PKG
---------   ------  ------------------------------------------
Enter package declarations as shown below
PROCESSO DE VALIDAÇÃO DE DADOS...
PROCEDURE PARA GERAÇÃO DE MOVIMENTAÇÃO DE NUMERARIOS PARA O VALE GERADO;
função de geração do contas a pagar;
```

### Assinaturas e Parâmetros

#### `GERAR_MOVIMENTACAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | FNUMTRANS | IN | NUMBER |
| 2 | FCODBANCO | IN | NUMBER |
| 3 | FVALOR | IN | NUMBER |
| 4 | FHISTORICO1 | IN | VARCHAR2 |
| 5 | FHISTORICO2 | IN | VARCHAR2 |
| 6 | FNUMCARR | IN | NUMBER |
| 7 | FCODCONTACRED | IN | NUMBER |
| 8 | FCODCONTADEB | IN | NUMBER |
| 9 | FCODFUNC | IN | NUMBER |
| 10 | FTIPOLANC | IN | VARCHAR2 |

#### `GERAR_PCLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | FRECNUM | IN | NUMBER |
| 2 | FDTLANC | IN | DATE |
| 3 | FCODCONTA | IN | NUMBER |
| 4 | FCODFORNEC | IN | NUMBER |
| 5 | FHISTORICO | IN | VARCHAR2 |
| 6 | FNUMNOTA | IN | NUMBER |
| 7 | FVALOR | IN | NUMBER |
| 8 | FDTVENC | IN | DATE |
| 9 | FVPAGO | IN | NUMBER |
| 10 | FDTPAGTO | IN | DATE |
| 11 | FLOCALIZACAO | IN | VARCHAR2 |
| 12 | FCODFILIAL | IN | VARCHAR2 |
| 13 | FTIPOLANC | IN | VARCHAR2 |
| 14 | FDTEMISSAO | IN | DATE |
| 15 | FNUMTRANS | IN | NUMBER |
| 16 | FTIPOPARCEIRO | IN | VARCHAR2 |
| 17 | FNOMEFUNC | IN | VARCHAR2 |
| 18 | FCODFORNECPRINC | IN | NUMBER |
| 19 | FHISTORICO2 | IN | VARCHAR2 |
| 20 | FMOEDA | IN | VARCHAR2 |
| 21 | FCODROTINABAIXA | IN | NUMBER |
| 22 | FNUMBANCO | IN | NUMBER |

#### `GERAR_VALE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | FCODFILIAL | IN | VARCHAR2 |
| 2 | FDTLANC | IN | DATE |
| 3 | FCODFUNC | IN | NUMBER |
| 4 | FHISTORICO | IN | VARCHAR2 |
| 5 | FTIPOLANC | IN | VARCHAR2 |
| 6 | FVALOR | IN | NUMBER |
| 7 | FNUMDOC | IN | NUMBER |
| 8 | FCODHIST | IN | NUMBER |
| 9 | FHISTORICO2 | IN | VARCHAR2 |
| 10 | FDTVENC | IN | DATE |
| 11 | FTIPOFUNC | IN | VARCHAR2 |
| 12 | FCODEMITE | IN | NUMBER |
| 13 | FDTTRANSF | IN | DATE |
| 14 | FCODFUNCORIG | IN | NUMBER |
| 15 | FCODEMITEORIG | IN | NUMBER |
| 16 | FCOBJUROS | IN | VARCHAR2 |
| 17 | FCODBANCO | IN | NUMBER |
| 18 | FDTDOC | IN | DATE |
| 19 | FCODROTINA | IN | NUMBER |
| 20 | FMOVNUMERARIO | IN | VARCHAR2 |
| 21 | FCODCONTACRED | IN | NUMBER |
| 22 | FCODCONTADEB | IN | NUMBER |

#### `PKG_VALES`

*Sem parâmetros.*

#### `PROXNUMLANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `PROXNUMTRANS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `PROXNUMVALE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `PROXRECNUMVALE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |

#### `VALIDARBANCO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | FCODBANCO | IN | NUMBER |

#### `VALIDARCONTA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | FCODCONTA | IN | NUMBER |

#### `VALIDARPARCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | FTIPO | IN | VARCHAR2 |
| 2 | FCODFUNC | IN | NUMBER |
| 3 | FCODFILIAL | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
