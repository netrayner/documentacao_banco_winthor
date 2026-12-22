# ⚙️ PROCEDURE: PRC_CONVERSAO_ESTOQUE_PACOTE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMOV](../tables/vendas/PCMOV.md), [PCPAIFILHO](../tables/outros/PCPAIFILHO.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
---------- --------------------------------------------------------------------------------------
Parametros do Sisgtema
vsusawms                       pcconsum.usawms%type;
Dados do Produto
Dados do Estoque do Produto na menor unidade de venda do produto
```

### Assinaturas e Parâmetros

#### `PRC_CONVERSAO_ESTOQUE_PACOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CONDVENDA | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_CODPROD | IN | NUMBER |
| 4 | P_QTSOLICITADA | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |
| 6 | P_NUMPED | IN | NUMBER |
| 7 | P_CODFUNC | IN | NUMBER |

---
*Documentação gerada automaticamente.*
