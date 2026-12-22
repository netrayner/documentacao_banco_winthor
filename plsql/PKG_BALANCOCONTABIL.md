# ⚙️ PACKAGE: PKG_BALANCOCONTABIL

**Tabelas `PC*` referenciadas:** [PCMODELOPC](../tables/outros/PCMODELOPC.md), [PCPLANOCONTA](../tables/financeiro/PCPLANOCONTA.md)

### Comentários do Código (Oracle)

```text
Natanael 31/07/2012
```

### Assinaturas e Parâmetros

#### `FNC_RETORNADADOS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODPLANOCONTA | IN | NUMBER |
| 3 | PANO | IN | NUMBER |
| 4 | PMESINICIAL | IN | NUMBER |
| 5 | PMESFINAL | IN | NUMBER |
| 6 | PTIPOCONTAIMPRESSO | IN | VARCHAR2 |
| 7 | PCONSOLIDAR | IN | VARCHAR2 |
| 8 | PAGRUPAFILIAL | IN | VARCHAR2 |
| 9 | PSALDOZERADO | IN | VARCHAR2 |
| 10 | PFORMARELATORIO | IN | VARCHAR2 |
| 11 | PFORNECSINTETICO | IN | VARCHAR2 |
| 12 | PQTDNIVEL | IN | NUMBER |
| 13 | PORDEMIMPRESSAO | IN | VARCHAR2 |
| 14 | PMODELO | IN | NUMBER |
| 15 | PCONSIDERACOMPORBALANCO | IN | VARCHAR2 |
| 16 | PCLIENTESINTETICO | IN | VARCHAR2 |
| 17 | PRCASINTETICO | IN | VARCHAR2 |
| 18 | PDESCONSIDERARCOMMOVSALDOZERO | IN | VARCHAR2 |

#### `PKG_BALANCOCONTABIL`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
