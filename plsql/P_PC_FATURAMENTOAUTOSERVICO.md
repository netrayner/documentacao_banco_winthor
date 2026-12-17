# ⚙️ PROCEDURE: P_PC_FATURAMENTOAUTOSERVICO

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCEMPR](../PCEMPR.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCUSUARI](../PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Verificando existencia de carregamento -1
Caso não exista deve incluir
Caso exista deve reabrir carregamento
Atualizando Dados do pedido para o faturamento
Realizando o Faturamento pelo Carregamento
```

### Assinaturas e Parâmetros

#### `P_PC_FATURAMENTOAUTOSERVICO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPEDIDO | IN | NUMBER |
| 2 | AMSGRETORNO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
