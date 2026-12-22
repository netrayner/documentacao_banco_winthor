# ⚙️ PROCEDURE: PRC_FECHAMENTO_CONVENIO

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCOB](../tables/core/PCCOB.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCDESD](../tables/outros/PCDESD.md), [PCFECHACONVENIO](../tables/outros/PCFECHACONVENIO.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCPARAMFILIAL](../tables/outros/PCPARAMFILIAL.md), [PCPLPAG](../tables/core/PCPLPAG.md), [PCPREST](../tables/financeiro/PCPREST.md)

### Assinaturas e Parâmetros

#### `PRC_FECHAMENTO_CONVENIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CODCONVENIADO | IN | NUMBER |
| 2 | P_MENSAGEM | IN/OUT | VARCHAR2 |
| 3 | P_CODCOOPERADO | IN | VARCHAR2 |
| 4 | P_CODCOB | IN | VARCHAR2 |
| 5 | P_DTVENC | IN | DATE |
| 6 | P_DUPLIC_BASE | IN | NUMBER |
| 7 | P_PREST_BASE | IN | VARCHAR2 |
| 8 | P_OBS | IN | VARCHAR2 |
| 9 | P_MANUAL | IN | VARCHAR2 |
| 10 | P_PLANOPAGTO | IN | NUMBER |
| 11 | P_DTBASE | IN | DATE |
| 12 | P_VALORTOTAL | IN | NUMBER |
| 13 | P_QTDPARCELAS | IN | NUMBER |

---
*Documentação gerada automaticamente.*
