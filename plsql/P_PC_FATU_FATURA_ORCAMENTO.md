# ⚙️ PROCEDURE: P_PC_FATU_FATURA_ORCAMENTO

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCLIENT](../PCCLIENT.md), [PCCOB](../PCCOB.md), [PCCONSUM](../PCCONSUM.md), [PCCRECLI](../PCCRECLI.md), [PCDEPTO](../PCDEPTO.md), [PCDOCC](../PCDOCC.md), [PCEMPR](../PCEMPR.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCGIRO](../PCGIRO.md), [PCLOGFATUR](../PCLOGFATUR.md), [PCMOV](../PCMOV.md), [PCNFBASE](../PCNFBASE.md), [PCNFSAID](../PCNFSAID.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPLPAG](../PCPLPAG.md), [PCPRACA](../PCPRACA.md), [PCPREST](../PCPREST.md), [PCPRODUT](../PCPRODUT.md), [PCTABPR](../PCTABPR.md), [PCTRIBUT](../PCTRIBUT.md), [PCUSUARI](../PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Obtem dados passados como parametros que sao :
Historico -------------------------------------
---------------  ---------------------------------------------------
```

### Assinaturas e Parâmetros

#### `P_PC_FATU_FATURA_ORCAMENTO`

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

---
*Documentação gerada automaticamente.*
