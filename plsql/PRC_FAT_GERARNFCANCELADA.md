# ⚙️ PROCEDURE: PRC_FAT_GERARNFCANCELADA

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCFILIAL](../PCFILIAL.md), [PCLOGFATUR](../PCLOGFATUR.md), [PCNFBASE](../PCNFBASE.md), [PCNFSAID](../PCNFSAID.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPRACA](../PCPRACA.md), [PCPRODUT](../PCPRODUT.md), [PCTABPR](../PCTABPR.md), [PCTABTRIB](../PCTABTRIB.md), [PCTRIBUT](../PCTRIBUT.md)

### Comentários do Código (Oracle)

```text
----------  -----------------------------------------------------
Declaracao de variaveis
Parametros do Sistema
Dados Filial
Dados Pedido
Dados Cliente
Dados Tributacao
```

### Assinaturas e Parâmetros

#### `PRC_FAT_GERARNFCANCELADA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_VNNUMNOTA | IN | NUMBER |
| 2 | P_VNNUMTRANSVENDA | IN | NUMBER |
| 3 | P_VSCODFILIAL | IN | VARCHAR2 |
| 4 | P_VNNUMPED | IN | NUMBER |
| 5 | P_VSSERIE | IN | VARCHAR2 |
| 6 | P_VSCODCOB | IN | VARCHAR2 |
| 7 | P_VDDATAEMISSAO | IN | DATE |
| 8 | P_VDDATASAIDA | IN | DATE |
| 9 | P_VNMATRICULA | IN | NUMBER |
| 10 | P_VSMENSAGEM | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
