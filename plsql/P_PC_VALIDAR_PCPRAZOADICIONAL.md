# ⚙️ PROCEDURE: P_PC_VALIDAR_PCPRAZOADICIONAL

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPRAZOADICIONAL](../tables/outros/PCPRAZOADICIONAL.md), [PCREGIAO](../tables/core/PCREGIAO.md), [PCSUPERV](../tables/core/PCSUPERV.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Historico ------------------------------------------------------------------
---------------   -------- --------------------------------------------------------------------
Parametros de entrada
Parametros de Saida
Dados do Cliente
Dados do RCA
Variaveis de Controle
Buscar dados do cliente
```

### Assinaturas e Parâmetros

#### `P_PC_VALIDAR_PCPRAZOADICIONAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDTDATA | IN | DATE |
| 2 | PDNUMREGIAO | IN | NUMBER |
| 3 | PDCODCLI | IN | NUMBER |
| 4 | PDCODUSUR | IN | NUMBER |
| 5 | PSORIGEMPEDIDO | IN | VARCHAR2 |
| 6 | PDCODPLPAG | IN | NUMBER |
| 7 | PNVLTOTAL | IN | NUMBER |
| 8 | PSCODFILIAL | IN | VARCHAR2 |
| 9 | PSMENSAGEM | OUT | VARCHAR2 |
| 10 | PDNUMDIAS | OUT | NUMBER |

---
*Documentação gerada automaticamente.*
