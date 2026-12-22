# ⚙️ FUNCTION: FN_INFO_PROD_PRECO

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCMARCA](../tables/core/PCMARCA.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCTRIBUT](../tables/fiscal/PCTRIBUT.md)

### Comentários do Código (Oracle)

```text
VARIAVEIS - FILIAL
VARIAVEIS - PARAMETROS (PARAMFILIAL)
pesquisa embalagem
Formatted on 25/05/2017 11:35:57 (QP5 v5.126)
```

### Assinaturas e Parâmetros

#### `FN_INFO_PROD_PRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | VFCODFILIAL | IN | VARCHAR2 |
| 2 | VFCODAUXILIAR | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
