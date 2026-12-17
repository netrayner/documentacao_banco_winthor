# ⚙️ PROCEDURE: PRC_CONVERSAO_ESTOQUE_AUTOSERV

**Tabelas `PC*` referenciadas:** [PCCONSUM](../PCCONSUM.md), [PCEST](../PCEST.md), [PCMOV](../PCMOV.md), [PCPRODUT](../PCPRODUT.md)

### Comentários do Código (Oracle)

```text
---------- ----------------------------------------------------------
Dados do Estoque do Produto em Unidade de Venda
Dados do Estoque do Produto em Caixa
Dados de Cadastro do Produto em unidade de venda
Dados de Cadastro do Produto em caixa
```

### Assinaturas e Parâmetros

#### `PRC_CONVERSAO_ESTOQUE_AUTOSERV`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODFILIAL | IN | VARCHAR2 |
| 2 | P_CODPROD | IN | NUMBER |
| 3 | P_QTSOLICITADA | IN | NUMBER |
| 4 | P_CODFUNCLANC | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
