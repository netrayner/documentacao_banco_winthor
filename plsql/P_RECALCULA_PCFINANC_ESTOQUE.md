# ⚙️ PROCEDURE: P_RECALCULA_PCFINANC_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCDEPTO](../PCDEPTO.md), [PCFINANC](../PCFINANC.md), [PCFINANC2](../PCFINANC2.md), [PCFORNEC](../PCFORNEC.md), [PCHISTEST](../PCHISTEST.md), [PCPRODUT](../PCPRODUT.md)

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
