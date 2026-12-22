# ⚙️ PROCEDURE: P_PC_CALCULARGIRODIA

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCMOV](../tables/vendas/PCMOV.md)

### Comentários do Código (Oracle)

```text
Pauta 63/2003 : retorna opção A - Ambos e cria opção E - Dias de Estoque
Tipo E - Dias de Estoque - Apenas utilizando dias do trimestre. Outros: M, A, S, D
Buscar dias de estoque no trimestre
Se número de dias de estoque do trimestre for zero -> mover 1
Pauta 63/2003: Altera cálculo de dias de estoque para utilizar apenas dias do trimestre
Cálculo do percentual de evolução - conforme opção M
```

### Assinaturas e Parâmetros

#### `P_PC_CALCULARGIRODIA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | DATA1 | IN | DATE |
| 2 | DATA2 | IN | DATE |

---
*Documentação gerada automaticamente.*
