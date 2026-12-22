# ⚙️ PROCEDURE: PRC_CONVERSAO_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCMOV](../tables/vendas/PCMOV.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
---------- ----------------------------------------------------------
Parametros do Sistema
Dados do Produto
Dados do Estoque do Produto na menor unidade de venda do produto
Dados do Estoque do Produto em Unidade de Venda
```

### Assinaturas e Parâmetros

#### `PRC_CONVERSAO_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODPROD | IN | NUMBER |
| 3 | P_QTSOLICITADA | IN | NUMBER |
| 4 | P_MENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
