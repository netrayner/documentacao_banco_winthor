# ⚙️ PROCEDURE: PRC_B2B_PEDIDO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../PCCLIENT.md), [PCCONSUM](../PCCONSUM.md), [PCECOMMERCEB2B](../PCECOMMERCEB2B.md), [PCECOMMERCEB2BPCPEDC](../PCECOMMERCEB2BPCPEDC.md), [PCECOMMERCEB2BPCPEDI](../PCECOMMERCEB2BPCPEDI.md), [PCECOMMERCEB2BPRODUTO](../PCECOMMERCEB2BPRODUTO.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDC](../PCPEDC.md), [PCPEDCTEMP](../PCPEDCTEMP.md), [PCPEDITEMP](../PCPEDITEMP.md), [PCPRODUT](../PCPRODUT.md), [PCUSUARI](../PCUSUARI.md), [PCUSURCLI](../PCUSURCLI.md), [PCUSURFORNEC](../PCUSURFORNEC.md)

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
