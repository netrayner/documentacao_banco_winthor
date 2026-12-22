# ⚙️ PROCEDURE: PRC_B2B_PAGAMENTO

**Tabelas `PC*` referenciadas:** [PCBLOQUEIOSPEDIDO](../tables/fiscal/PCBLOQUEIOSPEDIDO.md), [PCECOMMERCEB2B](../tables/vendas/PCECOMMERCEB2B.md), [PCECOMMERCEB2BPAGAMENTO](../tables/vendas/PCECOMMERCEB2BPAGAMENTO.md), [PCPEDC](../tables/vendas/PCPEDC.md)

### Comentários do Código (Oracle)

```text
VERIFICA SE O PEDIDO EXISTE NA TABELA DE INTEGRAÇÃO
VERIFICA O NUMPED
VERIFICA SE O PEDIDO EXISTE NA PAGAMENTOS
```

### Assinaturas e Parâmetros

#### `PRC_B2B_PAGAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPEDWEB | IN | NUMBER |

---
*Documentação gerada automaticamente.*
