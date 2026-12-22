# ⚙️ PROCEDURE: P_PC_CANCELA_NF_SR_ESTOQUE

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCENDERECO](../tables/estoque-wms/PCENDERECO.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCLANC](../tables/financeiro/PCLANC.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVEND](../tables/estoque-wms/PCMOVEND.md), [PCMOVLOTE](../tables/estoque-wms/PCMOVLOTE.md), [PCNFBASE](../tables/fiscal/PCNFBASE.md), [PCNFCAN](../tables/fiscal/PCNFCAN.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPREST](../tables/financeiro/PCPREST.md)

### Comentários do Código (Oracle)

```text
----------------  ------------------------------------------------
Variaveis Auxiliares para colunas de tabelas
Tabela PCMOV
Tabela PCNFSAID
Tabela PCCONSUM
Tabela PCEMPR
Variaveis temporarias
para o cancelamento da mov.do Estoque por Endereço - WMS
kenia reis -10/03/2005
```

### Assinaturas e Parâmetros

#### `P_PC_CANCELA_NF_SR_ESTOQUE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODIGOFUNCIONARIO | IN | VARCHAR2 |
| 2 | PNNUMTRANSVENDA | IN | NUMBER |
| 3 | PVC2MOTIVOCANCEL | IN | VARCHAR2 |
| 4 | PVC2MENSSAGEM | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
