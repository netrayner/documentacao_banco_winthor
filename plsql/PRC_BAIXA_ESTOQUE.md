# ⚙️ PROCEDURE: PRC_BAIXA_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORMPROD](../tables/outros/PCFORMPROD.md), [PCMOV](../tables/vendas/PCMOV.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
Variáveis
Registros
HISTÓRICO ***
Recupera o produto da PCMOV
Carrega as informações do produto
Carrega a quantidade em estoque
```

### Assinaturas e Parâmetros

#### `PRC_BAIXA_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_BAIXAESTGER | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
