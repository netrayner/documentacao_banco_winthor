# ⚙️ FUNCTION: F_CONSULTADADOS1017

**Tabelas `PC*` referenciadas:** [PCFILIAL](../PCFILIAL.md), [PCFORNEC](../PCFORNEC.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCPRODFILIAL](../PCPRODFILIAL.md), [PCPRODUT](../PCPRODUT.md), [PCUEPSSAIDUE](../PCUEPSSAIDUE.md), [PCUEPSSALDOENT](../PCUEPSSALDOENT.md), [PCUEPSSALDOSAID](../PCUEPSSALDOSAID.md)

### Comentários do Código (Oracle)

```text
Função para retorno de dados da rotina 1017
Criado por: Gleibe em 11/10/2021
Definição do Parâmetro pRELATORIO
'R45_UE' - RELATÓRIO 45 OPÇÃO UE (ÚLTIMA ENTRADA)
'R45_CC' - RELATÓRIO 45 OPÇÃO CC (CONTA CORRENTE)
ENTRADA NORMAL
Informações de Entradas
```

### Assinaturas e Parâmetros

#### `F_CONSULTADADOS1017`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIO | IN | DATE |
| 3 | PDTFIM | IN | DATE |
| 4 | PRELATORIO | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
