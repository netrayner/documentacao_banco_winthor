# ⚙️ PROCEDURE: P_CTBDELENCERRAMENTO

**Tabelas `PC*` referenciadas:** [PCENCERRAMENTO](../tables/outros/PCENCERRAMENTO.md), [PCFILASALDOCNB](../tables/financeiro/PCFILASALDOCNB.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md)

### Comentários do Código (Oracle)

```text
Variáveis.
Verificando se existe encerramento efetuados após ao que está sendo excluido
dentro do próprio exercício.
em exercícios posteriores.
```

### Assinaturas e Parâmetros

#### `P_CTBDELENCERRAMENTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PANO | IN | NUMBER |
| 3 | PCODENCERRAMENTO | IN | NUMBER |
| 4 | PRETORNO | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
