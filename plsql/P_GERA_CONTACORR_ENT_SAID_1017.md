# ⚙️ PROCEDURE: P_GERA_CONTACORR_ENT_SAID_1017

**Tabelas `PC*` referenciadas:** [PCDADOSGENERICOS](../PCDADOSGENERICOS.md), [PCHISTEST](../PCHISTEST.md), [PCMOV](../PCMOV.md), [PCMOVENT_SII](../PCMOVENT_SII.md), [PCMOVHISENT_SII](../PCMOVHISENT_SII.md), [PCMOVSAID_SII](../PCMOVSAID_SII.md), [PCNFENT](../PCNFENT.md), [PCNFSAID](../PCNFSAID.md)

### Comentários do Código (Oracle)

```text
Programa criado para manter um conta corrente das saidas com relação
às entradas
Definição de cursor
Definição das variáveis
V_MAXDATA     date;
Insere registro de historico de entradas
Apaga os registros de entrada do período informado em diante
Apaga os registros de historico do período informado em diante
Apaga os registros de saída do período informado em diante
Insere registro de controle de saída
```

### Assinaturas e Parâmetros

#### `P_GERA_CONTACORR_ENT_SAID_1017`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIAL | IN | DATE |
| 3 | PDTFINAL | IN | DATE |
| 4 | PCODPROD | IN | NUMBER |
| 5 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
