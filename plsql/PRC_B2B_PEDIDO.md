# ⚙️ PROCEDURE: PRC_B2B_PEDIDO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCECOMMERCEB2B](../tables/vendas/PCECOMMERCEB2B.md), [PCECOMMERCEB2BPCPEDC](../tables/vendas/PCECOMMERCEB2BPCPEDC.md), [PCECOMMERCEB2BPCPEDI](../tables/vendas/PCECOMMERCEB2BPCPEDI.md), [PCECOMMERCEB2BPRODUTO](../tables/vendas/PCECOMMERCEB2BPRODUTO.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCTEMP](../tables/fiscal/PCPEDCTEMP.md), [PCPEDITEMP](../tables/vendas/PCPEDITEMP.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCUSURCLI](../tables/outros/PCUSURCLI.md), [PCUSURFORNEC](../tables/compras/PCUSURFORNEC.md)

### Comentários do Código (Oracle)

```text
LOOP pedidos
VerIFica dados da configuração
Aplica regex no CPF/CNPJ
```

### Assinaturas e Parâmetros

#### `PRC_B2B_PEDIDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMPEDWEB | IN | VARCHAR2 |
| 2 | P_FILIAL | IN | VARCHAR2 |
| 3 | P_INTEGRADORA | IN | NUMBER |

---
*Documentação gerada automaticamente.*
