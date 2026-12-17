# ⚙️ PROCEDURE: PRC_CALCULAICMS_ST_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCHISTEST](../PCHISTEST.md), [PCMOV](../PCMOV.md), [PCMOVCOMPLE](../PCMOVCOMPLE.md), [PCNFENT](../PCNFENT.md), [PCPRODUT](../PCPRODUT.md), [PCTEMP_ENTRADA_ESTOQUE](../PCTEMP_ENTRADA_ESTOQUE.md)

### Comentários do Código (Oracle)

```text
Variáveis
selecionando a ultima data gerada no estoque anterior a 03-03-2008
Lista de produtos com estoque da filial informada
Obtendo valor de ICMS do dia (regredindo o estoque ate zerar)
```

### Assinaturas e Parâmetros

#### `PRC_CALCULAICMS_ST_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTESTOQUE | IN | DATE |
| 3 | PCODPROD | IN | NUMBER |
| 4 | MSG | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
