# ⚙️ PACKAGE: PKG_MOTIVOBLOQUEIO

**Tabelas `PC*` referenciadas:** [PCAUTORC](../tables/outros/PCAUTORC.md), [PCBLOQUEIO](../tables/outros/PCBLOQUEIO.md), [PCBLOQUEIOMULT](../tables/outros/PCBLOQUEIOMULT.md), [PCBLOQUEIOSPEDIDO](../tables/fiscal/PCBLOQUEIOSPEDIDO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONTROBLOQUEIO](../tables/outros/PCCONTROBLOQUEIO.md), [PCCONTROI](../tables/outros/PCCONTROI.md), [PCDESCONTO](../tables/vendas/PCDESCONTO.md), [PCEMPR](../tables/core/PCEMPR.md), [PCFILASUPPLI](../tables/outros/PCFILASUPPLI.md), [PCMOTBLOQUEIO](../tables/outros/PCMOTBLOQUEIO.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCORCAVENDAC](../tables/vendas/PCORCAVENDAC.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPEDICESTA](../tables/fiscal/PCPEDICESTA.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPRESTANTECIPADA](../tables/fiscal/PCPRESTANTECIPADA.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Assinaturas e Parâmetros

#### `FUNC_BLOQUEARCARTEIRADIGITAL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODCOB | IN | VARCHAR2 |

#### `F_BLOQUEARPAGAMENTOANTECIPADO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | PL/SQL BOOLEAN |
| 1 | VCPEDIDO | IN | PL/SQL RECORD |

#### `INSERTMOTIVO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PCODMOTIVO | IN | NUMBER |
| 3 | PMOTIVO | IN | VARCHAR2 |
| 4 | PTIPO | IN | VARCHAR2 |
| 5 | PCODMOTBLOQUEIO | IN | NUMBER |

#### `RETORNALISTAMOTIVOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PNUMPED | IN | NUMBER |

#### `VALIDAMOTIVOSBLOQUEIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNUMPED | IN | NUMBER |
| 1 | VCPEDIDO | IN | PL/SQL RECORD |
| 2 | PCODFUNC | IN | NUMBER |
| 3 | PCODROTINA | IN | NUMBER |
| 4 | PMATRICULAAUTORIZADOR | IN | NUMBER |

---
*Documentação gerada automaticamente.*
