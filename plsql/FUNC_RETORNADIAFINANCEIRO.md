# ⚙️ FUNCTION: FUNC_RETORNADIAFINANCEIRO

**Tabelas `PC*` referenciadas:** [PCAUXDIASFINANCEIRO](../tables/financeiro/PCAUXDIASFINANCEIRO.md), [PCDATAS](../tables/outros/PCDATAS.md), [PCDIASUTEIS](../tables/outros/PCDIASUTEIS.md)

### Comentários do Código (Oracle)

```text
Obtendo Parâmentros
```

### Assinaturas e Parâmetros

#### `FUNC_RETORNADIAFINANCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | DATE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PNUMDIAFLUXO | IN | NUMBER |
| 3 | PDATA | IN | DATE |
| 4 | PCONSIDERAFDS | IN | NUMBER |
| 5 | PTIPODIASFLUXO | IN | NUMBER |
| 6 | PTABELA | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
