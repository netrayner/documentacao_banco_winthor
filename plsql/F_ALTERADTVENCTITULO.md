# ⚙️ FUNCTION: F_ALTERADTVENCTITULO

**Tabelas `PC*` referenciadas:** [PCLANC](../tables/financeiro/PCLANC.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCPRESTPREFAT](../tables/fiscal/PCPRESTPREFAT.md)

### Comentários do Código (Oracle)

```text
Log da alteração será feito pela trigger de log da PCPREST
Log da alteração será feito pela trigger de log da PCLANC
```

### Assinaturas e Parâmetros

#### `F_ALTERADTVENCTITULO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | P_DATA_VENC | IN | DATE |
| 2 | P_NUMTRANSACAO | IN | NUMBER |
| 3 | P_TIPO_TITULO | IN | VARCHAR2 |
| 4 | P_MENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
