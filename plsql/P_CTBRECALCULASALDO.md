# ⚙️ PROCEDURE: P_CTBRECALCULASALDO

**Tabelas `PC*` referenciadas:** [PCLANCAMENTO](../tables/financeiro/PCLANCAMENTO.md), [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCSALDO](../tables/financeiro/PCSALDO.md), [PCVERIFICAFILA](../tables/outros/PCVERIFICAFILA.md)

### Assinaturas e Parâmetros

#### `P_CTBRECALCULASALDO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPLANOCONTA | IN | NUMBER |
| 3 | PMESINI | IN | NUMBER |
| 4 | PMESFIM | IN | NUMBER |
| 5 | PANO | IN | NUMBER |
| 6 | PCODREDUZIDO_PC | IN | VARCHAR2 |
| 7 | PSALDOINICIAL | IN | VARCHAR2 |
| 8 | PPROCESSARRECALCULOPENDENTE | IN | VARCHAR2 |
| 9 | PCONCILIAR | IN | VARCHAR2 |
| 10 | PCONTABILIZAR | IN | VARCHAR2 |
| 11 | RESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
