# ⚙️ PACKAGE: PKG_MOTIVOBLOQUEIO

**Tabelas `PC*` referenciadas:** [PCAUTORC](../PCAUTORC.md), [PCBLOQUEIO](../PCBLOQUEIO.md), [PCBLOQUEIOMULT](../PCBLOQUEIOMULT.md), [PCBLOQUEIOSPEDIDO](../PCBLOQUEIOSPEDIDO.md), [PCCLIENT](../PCCLIENT.md), [PCCOB](../PCCOB.md), [PCCONTROBLOQUEIO](../PCCONTROBLOQUEIO.md), [PCCONTROI](../PCCONTROI.md), [PCDESCONTO](../PCDESCONTO.md), [PCEMPR](../PCEMPR.md), [PCFILASUPPLI](../PCFILASUPPLI.md), [PCMOTBLOQUEIO](../PCMOTBLOQUEIO.md), [PCNFSAID](../PCNFSAID.md), [PCORCAVENDAC](../PCORCAVENDAC.md), [PCPEDC](../PCPEDC.md), [PCPEDI](../PCPEDI.md), [PCPEDICESTA](../PCPEDICESTA.md), [PCPLPAG](../PCPLPAG.md), [PCPRESTANTECIPADA](../PCPRESTANTECIPADA.md), [PCPRODUT](../PCPRODUT.md), [PCSUPPLICLIENTE](../PCSUPPLICLIENTE.md), [PCUSUARI](../PCUSUARI.md)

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
