# ⚙️ PROCEDURE: P_PC_LANCAMENTO_CORTE

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCARREGI](../PCCARREGI.md), [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCCORTE](../PCCORTE.md), [PCCORTEI](../PCCORTEI.md), [PCCRECLI](../PCCRECLI.md), [PCDISTRIB](../PCDISTRIB.md), [PCEMPR](../PCEMPR.md), [PCENDERECO](../PCENDERECO.md), [PCEST](../PCEST.md), [PCLOTE](../PCLOTE.md), [PCMENS](../PCMENS.md), [PCMOVEND](../PCMOVEND.md), [PCNFCAN](../PCNFCAN.md), [PCNFCANITEM](../PCNFCANITEM.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPRODUT](../PCPRODUT.md), [PCUSUARI](../PCUSUARI.md)

### Comentários do Código (Oracle)

```text
---------------  --------------------------------------------------
```

### Assinaturas e Parâmetros

#### `P_PC_LANCAMENTO_CORTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDDATACORTE | IN | DATE |
| 2 | PVC2EMITENTE | IN | VARCHAR2 |
| 3 | PNNUMEROCARRO | IN | NUMBER |
| 4 | PNCODIGOPRODUTO | IN | NUMBER |
| 5 | PNQTSEPARADA | IN | NUMBER |
| 6 | PVC2MENSSAGEM | OUT | VARCHAR2 |
| 7 | PVMOTIVO | IN | VARCHAR2 |
| 8 | PNSEQUENCIAITEM | IN | NUMBER |

---
*Documentação gerada automaticamente.*
