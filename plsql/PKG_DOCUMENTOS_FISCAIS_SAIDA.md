# ⚙️ PACKAGE: PKG_DOCUMENTOS_FISCAIS_SAIDA

**Tabelas `PC*` referenciadas:** [PCALIQUOTACF](../PCALIQUOTACF.md), [PCCFO](../PCCFO.md), [PCCFOPEXCDESTSITTRIBUT](../PCCFOPEXCDESTSITTRIBUT.md), [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCCUPOMFISCALX](../PCCUPOMFISCALX.md), [PCCUPOMFISCALZ](../PCCUPOMFISCALZ.md), [PCDESTSITTRIBUT](../PCDESTSITTRIBUT.md), [PCDESTSITTRIBUTIPI](../PCDESTSITTRIBUTIPI.md), [PCFILIAL](../PCFILIAL.md), [PCMOV](../PCMOV.md), [PCMOVCIAP](../PCMOVCIAP.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFBASE](../PCNFBASE.md), [PCNFSAID](../PCNFSAID.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODUT](../PCPRODUT.md), [PCVENDACONSUM](../PCVENDACONSUM.md)

### Comentários do Código (Oracle)

```text
PARÂMETROS DA TABELA PCCONSUM ------------------
PARÂMETROS DA TABELA PCFILIAL ------------------
DOCUMENTOS GERAIS ---------------------------
DOCUMENTOS FISCAIS -----------------------
```

### Assinaturas e Parâmetros

#### `F_DF_SAIDA_COMPLEM_COM_ITEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `F_DF_SAIDA_CUPOM_FISCAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `F_DF_SAIDA_DEVOLUCAO_FORNEC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `F_DF_SAIDA_NFCE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `F_DF_SAIDA_NORMAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `F_DF_SAIDA_REDUCAOZ_CANCEL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |
| 4 | P_ESPECIE | IN | VARCHAR2 |
| 5 | P_SERIE | IN | VARCHAR2 |

#### `F_DF_SAIDA_REDUCAOZ_NOTTRI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |
| 4 | P_ESPECIE | IN | VARCHAR2 |
| 5 | P_SERIE | IN | VARCHAR2 |

#### `F_DF_SAIDA_REDUCAOZ_TRIBUT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |
| 4 | P_ESPECIE | IN | VARCHAR2 |
| 5 | P_SERIE | IN | VARCHAR2 |

#### `F_DF_SAIDA_SEM_ITEM_C_FRETE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_DATA1 | IN | DATE |
| 3 | P_DATA2 | IN | DATE |

#### `PKG_DOCUMENTOS_FISCAIS_SAIDA`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
