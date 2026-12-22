# ⚙️ FUNCTION: FNC_B2B_PRECO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCECOMMERCEB2B](../tables/vendas/PCECOMMERCEB2B.md), [PCECOMMERCEB2BFILA](../tables/vendas/PCECOMMERCEB2BFILA.md), [PCECOMMERCEB2BPRODUTO](../tables/vendas/PCECOMMERCEB2BPRODUTO.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCTABPR](../tables/vendas/PCTABPR.md)

### Comentários do Código (Oracle)

```text
Fator de conversão
PARAMETROS
REGRA PARA PREÇO POR EMBALAGEM
Caso observação venha nula
verifica se o EAN existe
```

### Assinaturas e Parâmetros

#### `FNC_B2B_PRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |

---
*Documentação gerada automaticamente.*
