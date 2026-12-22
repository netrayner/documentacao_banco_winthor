# ⚙️ PROCEDURE: PRC_FAT_VALIDACOES

**Tabelas `PC*` referenciadas:** [PCEMPR](../tables/core/PCEMPR.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md)

### Comentários do Código (Oracle)

```text
Verificar dados do carregamento
Pedidos ja faturados anteriormente
0 - Seleciona a Matricula do funcionario
```

### Assinaturas e Parâmetros

#### `PRC_FAT_VALIDACOES`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCAREGAMENTO | IN | NUMBER |
| 2 | PVC2EMITENTE | IN | VARCHAR2 |
| 3 | VNMATRICULAFUNCIONARIO | IN/OUT | NUMBER |
| 4 | VNNUMPED | IN/OUT | NUMBER |
| 5 | PSMENSAGEM | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
