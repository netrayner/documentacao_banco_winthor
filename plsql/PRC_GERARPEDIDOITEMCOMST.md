# ⚙️ PROCEDURE: PRC_GERARPEDIDOITEMCOMST

**Tabelas `PC*` referenciadas:** [PCCARREG](../PCCARREG.md), [PCCONSUM](../PCCONSUM.md), [PCORIGEMPRECO](../PCORIGEMPRECO.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPRODUT](../PCPRODUT.md), [PCUSUARI](../PCUSUARI.md), [PCVENDACONSUM](../PCVENDACONSUM.md)

### Comentários do Código (Oracle)

```text
--------------  ----------------------------------------------------------
DECLARACAO DE VARIAVEIS
vbvalido BOOLEAN;
Verificar se o pedido é Balcão Reserva para gerar nr. de carregamento diferente
```

### Assinaturas e Parâmetros

#### `PRC_GERARPEDIDOITEMCOMST`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PNUMPEDST | OUT | NUMBER |
| 3 | PMSG | OUT | VARCHAR2 |
| 4 | P_NUM_PEDIDO | IN | NUMBER |

---
*Documentação gerada automaticamente.*
