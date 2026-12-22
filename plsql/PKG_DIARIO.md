# ⚙️ PACKAGE: PKG_DIARIO

**Tabelas `PC*` referenciadas:** [PCCONFFILIAL](../tables/outros/PCCONFFILIAL.md), [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md)

### Assinaturas e Parâmetros

#### `FNC_RETORNADADOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPLANOCONTA | IN | NUMBER |
| 3 | PANO | IN | NUMBER |
| 4 | PDATAINICIAL | IN | DATE |
| 5 | PDATAFINAL | IN | DATE |
| 6 | PCONSOLIDAR | IN | VARCHAR2 |
| 7 | PCONTANALITICA | IN | VARCHAR2 |
| 8 | PMODELO | IN | VARCHAR2 |
| 9 | PORDEMIMPRESSAO | IN | VARCHAR2 |
| 10 | PAGRUPAFILIAL | IN | VARCHAR2 |

#### `PKG_DIARIO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
