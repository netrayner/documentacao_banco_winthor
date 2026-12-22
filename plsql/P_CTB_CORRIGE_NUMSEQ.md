# ⚙️ PROCEDURE: P_CTB_CORRIGE_NUMSEQ

**Tabelas `PC*` referenciadas:** [PCENCERRAMENTO](../tables/outros/PCENCERRAMENTO.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md)

### Comentários do Código (Oracle)

```text
Verificação de duplicados. Se houver, a procedure não pode corrigir o NUMSEQ.
Os lançamentos duplicados deverão ser corrigidos primeiro (correção manual via conexão remota).
```

### Assinaturas e Parâmetros

#### `P_CTB_CORRIGE_NUMSEQ`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | RESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
