# ⚙️ PROCEDURE: P_CTBRECALCULASALDOPARCEIRO

**Tabelas `PC*` referenciadas:** [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCSALDOPARCEIROS](../tables/financeiro/PCSALDOPARCEIROS.md), [PCVERIFICAFILA](../tables/outros/PCVERIFICAFILA.md)

### Assinaturas e Parâmetros

#### `P_CTBRECALCULASALDOPARCEIRO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPLANOCONTA | IN | NUMBER |
| 3 | PMESINI | IN | NUMBER |
| 4 | PMESFIM | IN | NUMBER |
| 5 | PANO | IN | NUMBER |
| 6 | PCODREDUZIDO_PC | IN | VARCHAR2 |
| 7 | PSALDOINICIAL | IN | VARCHAR2 |
| 8 | RESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
