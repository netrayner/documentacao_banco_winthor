# ⚙️ FUNCTION: FORMATARULTIMODIGPRECO

**Tabelas `PC*` referenciadas:** [PCFAIXAULTDIGITOVENDA](../tables/vendas/PCFAIXAULTDIGITOVENDA.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCULTIMODIGITOVENDA](../tables/vendas/PCULTIMODIGITOVENDA.md)

### Comentários do Código (Oracle)

```text
Parametro para arredondamento
Parametro para indicar apartir de qual valor irá começar a alterar o último digito
Parametro para indicar apartir de qual valor irá considerar a variação em unidade e não mais em decimais
```

### Assinaturas e Parâmetros

#### `FORMATARULTIMODIGPRECO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PVALORORIG | IN | NUMBER |

---
*Documentação gerada automaticamente.*
