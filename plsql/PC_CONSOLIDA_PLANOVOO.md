# ⚙️ PROCEDURE: PC_CONSOLIDA_PLANOVOO

**Tabelas `PC*` referenciadas:** [PCDTPROD](../PCDTPROD.md), [PCESTCOM](../PCESTCOM.md), [PCHISTEST](../PCHISTEST.md), [PCLOGERRO](../PCLOGERRO.md), [PCLOGJOB](../PCLOGJOB.md), [PCMOV](../PCMOV.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md), [PCPRODUT](../PCPRODUT.md)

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
