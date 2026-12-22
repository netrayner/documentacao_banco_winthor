# ⚙️ PROCEDURE: PRC_FATC_BUSCA_NUM_NOTA_TRANS

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCFILIAL](../tables/core/PCFILIAL.md)

### Comentários do Código (Oracle)

```text
Parametros de Entrada
Parametros de Saida
-----------  -----------------------------------------------------------------
Obtem o ultimo n. dado a uma nota fiscal e
a uma transacao na tabela PCCONSUM.
```

### Assinaturas e Parâmetros

#### `PRC_FATC_BUSCA_NUM_NOTA_TRANS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNTIPOCONDICAOVENDA | IN | NUMBER |
| 2 | PVC2CODIGOFILIAL | IN | VARCHAR2 |
| 3 | PNNUMNOTA | OUT | NUMBER |
| 4 | PNNUMTRANSACAOVENDA | OUT | NUMBER |
| 5 | PSMENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
