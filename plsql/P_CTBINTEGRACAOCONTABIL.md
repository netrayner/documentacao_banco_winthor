# ⚙️ PROCEDURE: P_CTBINTEGRACAOCONTABIL

**Tabelas `PC*` referenciadas:** [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOVCR](../tables/financeiro/PCMOVCR.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCREGRACONTABIL](../tables/financeiro/PCREGRACONTABIL.md)

### Assinaturas e Parâmetros

#### `P_CTBINTEGRACAOCONTABIL`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODREGRA | IN | NUMBER |
| 3 | PDTINICIO | IN | DATE |
| 4 | PDTFINAL | IN | DATE |
| 5 | PCODPLANOCONTA | IN | NUMBER |
| 6 | PCODFATOGERADOR | IN | NUMBER |
| 7 | PEXCLUIREGISTROS | IN | VARCHAR2 |
| 8 | PCONSOLIDAR | IN | VARCHAR2 |
| 9 | PNUMTRANSOPERACAO | IN | NUMBER |
| 10 | RESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
