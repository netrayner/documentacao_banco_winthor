# ⚙️ PROCEDURE: PRC_MONTAGEMKIT

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMPROD](../tables/outros/PCFORMPROD.md), [PCMOV](../tables/vendas/PCMOV.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
Manutenção -----------------------------------------------------------
```

### Assinaturas e Parâmetros

#### `PRC_MONTAGEMKIT`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_VALIDAESTOQUE | IN | VARCHAR2 |
| 2 | P_MATRICULA | IN | NUMBER |
| 3 | P_CODFILIAL | IN | VARCHAR2 |
| 4 | P_NUMPED | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |
| 6 | P_CODPROD | IN | NUMBER |
| 7 | P_NUMSEQ | IN | NUMBER |

---
*Documentação gerada automaticamente.*
