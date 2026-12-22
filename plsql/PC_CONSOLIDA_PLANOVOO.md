# ⚙️ PROCEDURE: PC_CONSOLIDA_PLANOVOO

**Tabelas `PC*` referenciadas:** [PCDTPROD](../tables/outros/PCDTPROD.md), [PCESTCOM](../tables/compras/PCESTCOM.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCLOGERRO](../tables/outros/PCLOGERRO.md), [PCLOGJOB](../tables/outros/PCLOGJOB.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
-- OBJETIVOS : Consolidacao de dados para o PLANO DE VOO
HISTORICO DE ALTERACOES*********************************
-------------------  ------------------------------------------------------
-- Cursor para consolidacao de PRODUTOS
ALTERADO EM 30.05.20O1 POR FABIO
O PROPRIO DECODE JA GARANTE QUE SOMENTE SERAO SOMADOS PRODUTOS COM
CODIGO DA OPERACAO E ( ENTRADA ) OU S ( SAIDA )
```

### Assinaturas e Parâmetros

#### `PC_CONSOLIDA_PLANOVOO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PDTINICIO | IN | DATE |
| 2 | PDTTERMINO | IN | DATE |
| 3 | POPCAO | IN | VARCHAR2 |
| 4 | PMENSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
