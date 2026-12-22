# ⚙️ FUNCTION: F_CONSULTADADOS1017

**Tabelas `PC*` referenciadas:** [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUEPSSAIDUE](../tables/outros/PCUEPSSAIDUE.md), [PCUEPSSALDOENT](../tables/financeiro/PCUEPSSALDOENT.md), [PCUEPSSALDOSAID](../tables/financeiro/PCUEPSSALDOSAID.md)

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
