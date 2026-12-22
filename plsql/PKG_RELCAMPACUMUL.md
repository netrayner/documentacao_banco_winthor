# ⚙️ PACKAGE: PKG_RELCAMPACUMUL

**Tabelas `PC*` referenciadas:** [PCBRINDEEX](../tables/vendas/PCBRINDEEX.md), [PCBRINDEEXPREMIO](../tables/vendas/PCBRINDEEXPREMIO.md), [PCBRINDEEXVALIDACOES](../tables/vendas/PCBRINDEEXVALIDACOES.md), [PCDEPTO](../tables/core/PCDEPTO.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCGRUPOSCAMPANHAC](../tables/vendas/PCGRUPOSCAMPANHAC.md), [PCGRUPOSCAMPANHAI](../tables/vendas/PCGRUPOSCAMPANHAI.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCSECAO](../tables/core/PCSECAO.md)

### Comentários do Código (Oracle)

```text
Responsável  : Rodrigo Santos
Dt. Criação  : 16/04/2013
Objetivo     : Massa de dados inteligente para relatórios de campanhas acumulativas(Brinde Express)
Tipos declarados externamente
```

### Assinaturas e Parâmetros

#### `PKG_RELCAMPACUMUL`

*Sem parâmetros.*

#### `REL_SINTETICO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PCODCAMP | IN | NUMBER |
| 2 | PCODSUPERV | IN | NUMBER |
| 3 | PCODRCA | IN | NUMBER |
| 4 | PCODCLI | IN | NUMBER |

---
*Documentação gerada automaticamente.*
