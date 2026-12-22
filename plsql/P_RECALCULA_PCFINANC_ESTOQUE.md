# ⚙️ PROCEDURE: P_RECALCULA_PCFINANC_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCDEPTO](../tables/core/PCDEPTO.md), [PCFINANC](../tables/financeiro/PCFINANC.md), [PCFINANC2](../tables/financeiro/PCFINANC2.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
(TRATAMENTO PARA NOVO PROCESSO DE BANCOS/CAIXAS COM MULTIPLAS FILIAIS)
```

### Assinaturas e Parâmetros

#### `P_RECALCULA_PCFINANC_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDATA_RECALCULO | IN | DATE |
| 2 | PCODIGOFILIAL | IN | VARCHAR2 |
| 3 | PCODIGOPRODUTO | IN | NUMBER |

---
*Documentação gerada automaticamente.*
