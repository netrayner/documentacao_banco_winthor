# ⚙️ PROCEDURE: PRC_B2B_PAGAMENTO

**Tabelas `PC*` referenciadas:** [PCBLOQUEIOSPEDIDO](../PCBLOQUEIOSPEDIDO.md), [PCECOMMERCEB2B](../PCECOMMERCEB2B.md), [PCECOMMERCEB2BPAGAMENTO](../PCECOMMERCEB2BPAGAMENTO.md), [PCPEDC](../PCPEDC.md)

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
