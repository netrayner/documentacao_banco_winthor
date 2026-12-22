# ⚙️ PROCEDURE: PROC_ENCONTRAPERLUC

**Tabelas `PC*` referenciadas:** [PCCOMISSAOPLPAG](../tables/fiscal/PCCOMISSAOPLPAG.md), [PCCOMISSAOREGIAO](../tables/fiscal/PCCOMISSAOREGIAO.md), [PCCOMISSAOUSUR](../tables/fiscal/PCCOMISSAOUSUR.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCORIGEMCOMIS](../tables/outros/PCORIGEMCOMIS.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODFILIAL](../tables/outros/PCPRODFILIAL.md), [PCTABCOMISS](../tables/fiscal/PCTABCOMISS.md)

### Assinaturas e Parâmetros

#### `PROC_ENCONTRAPERLUC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_REGITEM | IN | PL/SQL RECORD |
| 2 | P_REGPEDIDO | IN | PL/SQL RECORD |
| 3 | P_REGCLIENTE | IN | PL/SQL RECORD |
| 4 | P_REGPRODUTO | IN/OUT | PL/SQL RECORD |
| 5 | P_REGPRECOS | IN/OUT | PL/SQL RECORD |
| 6 | P_REGRCA | IN | PL/SQL RECORD |
| 7 | P_REGREGIAO | IN | PL/SQL RECORD |
| 8 | P_REGFILIAL | IN | PL/SQL RECORD |
| 9 | P_PERLUCSEMRED | OUT | NUMBER |
| 10 | P_VLCUSTOFIN | OUT | NUMBER |
| 11 | P_MENSAGEM | OUT | VARCHAR2 |
| 12 | GREGPCCONSUM | IN | PL/SQL RECORD |
| 13 | MSG | IN/OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
