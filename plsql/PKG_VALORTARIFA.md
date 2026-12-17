# ⚙️ PACKAGE: PKG_VALORTARIFA

**Tabelas `PC*` referenciadas:** [PCBANCO](../PCBANCO.md), [PCCLIENT](../PCCLIENT.md), [PCCOB](../PCCOB.md), [PCCONSUM](../PCCONSUM.md), [PCFORMAPGTOPEDIDO](../PCFORMAPGTOPEDIDO.md), [PCPARAMFAT](../PCPARAMFAT.md), [PCPARAMFILIAL](../PCPARAMFILIAL.md), [PCPEDC](../PCPEDC.md), [PCPEDCVCTO](../PCPEDCVCTO.md), [PCPLPAG](../PCPLPAG.md), [PCPLPAGPARCELAS](../PCPLPAGPARCELAS.md), [PCSUPPLICLIENTE](../PCSUPPLICLIENTE.md), [PCSUPPLIPARAMFAT](../PCSUPPLIPARAMFAT.md)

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
