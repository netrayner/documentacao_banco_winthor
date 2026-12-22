# ⚙️ PACKAGE: PKG_CORTE

**Tabelas `PC*` referenciadas:** [PCCARREG](../tables/vendas/PCCARREG.md), [PCCONSUM](../tables/outros/PCCONSUM.md), [PCCORTE](../tables/outros/PCCORTE.md), [PCCORTEI](../tables/outros/PCCORTEI.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCESTENDERECO](../tables/fiscal/PCESTENDERECO.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCMOVENDPEND](../tables/estoque-wms/PCMOVENDPEND.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUSUARI](../tables/core/PCUSUARI.md), [PCWMS](../tables/estoque-wms/PCWMS.md)

### Comentários do Código (Oracle)

```text
To modify this template, edit file PKGSPEC.TXT in TEMPLATE
directory of SQL Navigator
Purpose: Briefly explain the functionality of the package
MODIFICATION HISTORY
Person         Date                Comments
---------      ------              ------------------------------------------
F.santos       28/05/2007 08:48    Criada para realizar corte total por produto
Enter package declarations as shown below
```

### Assinaturas e Parâmetros

#### `PKG_CORTE`

*Sem parâmetros.*

#### `WMS_SELECIONAPCPEDI`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PFILIAL | IN | VARCHAR2 |
| 2 | PCCODPROD | IN | NUMBER |
| 3 | PCDATAINICIAL | IN | DATE |
| 4 | PCDATAFINAL | IN | DATE |
| 5 | PCROTA | IN | NUMBER |
| 6 | PCQTSEPARADA | IN | NUMBER |
| 7 | PCPEDIDO | IN | VARCHAR2 |
| 8 | PCMATRICULA | IN | NUMBER |
| 9 | PCROTINA | IN | NUMBER |
| 10 | PCRESULTADO | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
