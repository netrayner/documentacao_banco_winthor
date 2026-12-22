# ⚙️ PROCEDURE: PRC_FAT_BUSCARDADOSOUTRASDESP

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCTRIBOUTROS](../tables/outros/PCTRIBOUTROS.md)

### Comentários do Código (Oracle)

```text
tabela PCFILIAL
Tabela PCTRIBOUTROS
Tarefa 19899: Definicao de aliquota de despesas acessorias por filial
Tarefa 19899: Definicao de aliquota de desp. acessorias atraves de tabela
```

### Assinaturas e Parâmetros

#### `PRC_FAT_BUSCARDADOSOUTRASDESP`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSTIPOALIQOUTRASDESP | IN | VARCHAR2 |
| 2 | PSCODFILIALNF | IN | VARCHAR2 |
| 3 | PSUF_CLIENTE | IN | VARCHAR2 |
| 4 | PBPESSOAFISICA | IN | PL/SQL BOOLEAN |
| 5 | VNALIQICMOUTRASDESP | IN/OUT | NUMBER |
| 6 | VNALIQICMINTEROUTRASDESP | IN/OUT | NUMBER |
| 7 | VNPERCICMFRETE | IN/OUT | NUMBER |
| 8 | PMENSAGEM | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
