# ⚙️ PROCEDURE: PRC_GERARPEDIDOITEMCOMST

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCORIGEMPRECO](../tables/vendas/PCORIGEMPRECO.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCVENDACONSUM](../tables/vendas/PCVENDACONSUM.md)

### Comentários do Código (Oracle)

```text
--------------  ----------------------------------------------------------
DECLARACAO DE VARIAVEIS
vbvalido BOOLEAN;
Verificar se o pedido é Balcão Reserva para gerar nr. de carregamento diferente
```

### Assinaturas e Parâmetros

#### `PRC_GERARPEDIDOITEMCOMST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PNUMPEDST | OUT | NUMBER |
| 3 | PMSG | OUT | VARCHAR2 |
| 4 | P_NUM_PEDIDO | IN | NUMBER |

---
*Documentação gerada automaticamente.*
