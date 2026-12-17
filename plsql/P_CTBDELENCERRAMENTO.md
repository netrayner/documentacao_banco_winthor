# ⚙️ PROCEDURE: P_CTBDELENCERRAMENTO

**Tabelas `PC*` referenciadas:** [PCENCERRAMENTO](../PCENCERRAMENTO.md), [PCFILASALDOCNB](../PCFILASALDOCNB.md), [PCLANCAMENTO](../PCLANCAMENTO.md), [PCMODELOPC](../PCMODELOPC.md)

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
