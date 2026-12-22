# ⚙️ PACKAGE: PKG_INDUCAOLOTEVAREJO

**Tabelas `PC*` referenciadas:** [PCCONSUM](../tables/outros/PCCONSUM.md), [PCEMBALAGEM](../tables/core/PCEMBALAGEM.md), [PCEMPR](../tables/core/PCEMPR.md), [PCEST](../tables/estoque-wms/PCEST.md), [PCLOTE](../tables/estoque-wms/PCLOTE.md), [PCLOTEDESD](../tables/estoque-wms/PCLOTEDESD.md), [PCLOTELOJA](../tables/estoque-wms/PCLOTELOJA.md), [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCMOVLOJA](../tables/outros/PCMOVLOJA.md), [PCMOVLOJAITEM](../tables/outros/PCMOVLOJAITEM.md), [PCMOVLOJAITEMLOTE](../tables/estoque-wms/PCMOVLOJAITEMLOTE.md), [PCPEDIECF](../tables/fiscal/PCPEDIECF.md), [PCPRODUT](../tables/core/PCPRODUT.md)

### Comentários do Código (Oracle)

```text
--Criação dos type necessários
1º Serviço: Abastescimento
2º Serviço: Abastescimento
3º Serviço: Abastescimento
6º Serviço: Abastescimento
4º Serviço: Venda
5º Serviço: Venda
7º Serviço: Abastescimento
?????
```

### Assinaturas e Parâmetros

#### `LOTEBAIXAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNNUMPEDECF | IN | NUMBER |

#### `LOTECRIAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PDVALIDADE | IN | DATE |
| 5 | PSCODAGREGACAO | IN | VARCHAR2 |
| 6 | PDDTFABRICACAO | IN | DATE |
| 7 | PNQUANTIDADE | IN | NUMBER |

#### `LOTEEXISTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | VARCHAR2 |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |

#### `LOTEGRAVAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODMOVLOJA | IN | NUMBER |
| 2 | PNNUMLOTE | IN | NUMBER |
| 3 | PSACAO | IN | VARCHAR2 |

#### `LOTEINDICAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODMOVLOJA | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |

#### `LOTEINDUZIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | PSCODFILIAL | IN | VARCHAR2 |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PNQTPRODUTO | IN | NUMBER |

#### `LOTEPERSISTIR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODMOVLOJA | IN | NUMBER |
| 2 | PNCODPROD | IN | NUMBER |
| 3 | PSNUMLOTE | IN | VARCHAR2 |
| 4 | PNQUANTIDADE | IN | NUMBER |
| 5 | PSCODAGREGACAO | IN | VARCHAR2 |
| 6 | PSACAO | IN | VARCHAR2 |

#### `LOTERECALCULAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PNCODMOVLOJA | IN | NUMBER |

#### `PKG_INDUCAOLOTEVAREJO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
