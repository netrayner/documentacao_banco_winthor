# ⚙️ PROCEDURE: PRC_BAIXA_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../PCCONSUM.md), [PCEMBALAGEM](../PCEMBALAGEM.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCFORMPROD](../PCFORMPROD.md), [PCMOV](../PCMOV.md), [PCPRODUT](../PCPRODUT.md)

### Comentários do Código (Oracle)

```text
Variáveis
Registros
HISTÓRICO ***
Recupera o produto da PCMOV
Carrega as informações do produto
Carrega a quantidade em estoque
```

### Assinaturas e Parâmetros

#### `PRC_BAIXA_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_NUMTRANSITEM | IN | NUMBER |
| 2 | P_BAIXAESTGER | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
