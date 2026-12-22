# ⚙️ PROCEDURE: P_GERA_CONTACORR_ENTRADA_SAIDA

**Tabelas `PC*` referenciadas:** [PCDADOS1070_TEMP](../tables/outros/PCDADOS1070_TEMP.md), [PCHISTEST](../tables/estoque-wms/PCHISTEST.md), [PCHISTMOVENT](../tables/fiscal/PCHISTMOVENT.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVENT](../tables/outros/PCMOVENT.md), [PCMOVSAID](../tables/outros/PCMOVSAID.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md)

### Comentários do Código (Oracle)

```text
PRAGMA AUTONOMOUS_TRANSACTION; --
Programa criado para manter um conta corrente das saidas com relação
às entradas
Definição de cursor
Definição das variáveis
Insere registro de historico de entradas
Apaga os registros de entrada do período informado em diante
Apaga os registros de historico do período informado em diante
Apaga os registros de saída do período informado em diante
Insere registro de controle de saída
```

### Assinaturas e Parâmetros

#### `P_GERA_CONTACORR_ENTRADA_SAIDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCODPROD | IN | NUMBER |
| 5 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
