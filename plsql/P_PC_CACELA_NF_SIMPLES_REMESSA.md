# ⚙️ PROCEDURE: P_PC_CACELA_NF_SIMPLES_REMESSA

**Tabelas `PC*` referenciadas:** [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFSAID](../tables/vendas/PCNFSAID.md)

### Comentários do Código (Oracle)

```text
Variaveis Auxiliares para colunas de tabelas
Tabela PCMOV
Tabela PCNFSAID
Tabela PCEMPR
1-Selec?o dos dados "estaticos" para todos os produtos de uma nota, na tabela PCMOV
2-Selec?o dos dados do cabecalho da nota, na tabela PCNFSAID
Atualiza o Estoque --
```

### Assinaturas e Parâmetros

#### `P_PC_CACELA_NF_SIMPLES_REMESSA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODIGOFUNCIONARIO | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PVC2MOTIVOCANCEL | IN | VARCHAR2 |
| 4 | PVC2MENSSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
