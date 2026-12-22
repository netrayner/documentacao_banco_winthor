# ⚙️ PROCEDURE: P_PC_CACELA_NF_CEARA

**Tabelas `PC*` referenciadas:** [PCCLIENT](../tables/core/PCCLIENT.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCLOGCR](../tables/outros/PCLOGCR.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPREST](../tables/financeiro/PCPREST.md), [PCUSUARI](../tables/core/PCUSUARI.md)

### Comentários do Código (Oracle)

```text
Variaveis Auxiliares para colunas de tabelas
(variaveis de memoria que abstraem as colunas selecionadas de uma tabela)
Tabela PCMOV
Tabela PCPEDC
Tabela PCPEDI
Tabela PCNFSAID
Variaveis para Atualizacao do PCCARREG
1-Selec?o dos dados "estaticos" para todos os produtos de uma nota, na tabela PCMOV
2-Selec?o dos dados do cabecalho da nota, na tabela PCNFSAID
```

### Assinaturas e Parâmetros

#### `P_PC_CACELA_NF_CEARA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODIGOFUNCIONARIO | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PVC2MOTIVOCANCEL | IN | VARCHAR2 |
| 4 | PVC2MENSSAGEM | OUT | VARCHAR2 |
| 5 | PNNUMNOTAGERADA | OUT | NUMBER |

---
*Documentação gerada automaticamente.*
