# ⚙️ PACKAGE: PKG_VALORTARIFA

**Tabelas `PC*` referenciadas:** [PCBANCO](../tables/core/PCBANCO.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCFORMAPGTOPEDIDO](../tables/vendas/PCFORMAPGTOPEDIDO.md), [PCPARAMFAT](../tables/outros/PCPARAMFAT.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDCVCTO](../tables/vendas/PCPEDCVCTO.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPLPAGPARCELAS](../tables/outros/PCPLPAGPARCELAS.md), [PCSUPPLICLIENTE](../tables/vendas/PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../tables/outros/PCSUPPLIPARAMFAT.md)

### Assinaturas e Parâmetros

#### `CALCULARNUMPARCELAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PCODPLPAG | IN | NUMBER |
| 2 | PNUMPED | IN | NUMBER |
| 3 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |

#### `GRAVARLOG`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PPARAMS | IN/OUT | PL/SQL RECORD |
| 2 | PSLINHAMSG | IN | VARCHAR2 |

#### `PKG_VALORTARIFA`

*Sem parâmetros.*

#### `RETORNARNUMPARCELASCOBRABOLETO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | VSCOBRARVLTARIFAPARC1 | IN | VARCHAR2 |
| 2 | VNNUMPARC | IN | NUMBER |

#### `VALORTARIFA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | NUMBER |
| 1 | PNUMPED | IN | NUMBER |
| 2 | PVLTOTGER | IN | NUMBER |
| 3 | PVSCODIGOCOBRANCA | IN | VARCHAR2 |
| 4 | PVSCODCOBPEDIDO | IN | VARCHAR2 |
| 5 | P_FORMAPGTOPEDIDO | IN | PL/SQL RECORD |

---
*Documentação gerada automaticamente.*
