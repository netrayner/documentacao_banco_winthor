# ⚙️ PACKAGE: PKG_PATRIMONIO

**Tabelas `PC*` referenciadas:** [PCDADOS1070_TEMP](../tables/outros/PCDADOS1070_TEMP.md)

### Comentários do Código (Oracle)

```text
Paramêtros de execução
Execução complenta
Listando entradas
Listando entradas canceladas
Listando entradas de produção
Listando ajustes de custo pela movimentação de importação.
Listando saídas
Listando saídas canceladas
Registrar ID na tabela PCDADOS1070_TEMP
Observações:
Os parametros de imobilizado e consumo são utilizado na geração da tabela de itens a
serem pesquisados, logo nas selects principais não é necessário informar esses dois parametros
```

### Assinaturas e Parâmetros

#### `EXECUTAR`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `EXECUTAR_TESTE_UNITARIO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PDTINICIO | IN | DATE |
| 3 | PDTFIM | IN | DATE |
| 4 | PGERA_NF_CANCELADAS | IN | VARCHAR2 |
| 5 | PNUMCASAS_QT | IN | NUMBER |
| 6 | PNUMCASAS_UNIT | IN | NUMBER |
| 7 | PEXIBITV14 | IN | VARCHAR2 |
| 8 | PCODFISCAL | IN | VARCHAR2 |
| 9 | PNUMNOTA1 | IN | NUMBER |
| 10 | PNUMNOTA2 | IN | NUMBER |
| 11 | PUTILIZOULISTAPRODUTO | IN | VARCHAR2 |
| 12 | PDESCONS_USOCONSUMO | IN | VARCHAR2 |
| 13 | PDESCONS_IMOBILIZADO | IN | VARCHAR2 |

#### `OBTERENTRADAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERENTRADASAJUSTECUSTO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERENTRADASCANCELADAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERENTRADASPRODUCAO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERENTRADASPRODUCAO_CANC`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERID`

*Sem parâmetros.*

#### `OBTERSAIDAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `OBTERSAIDASCANCELADAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PARAMETROS | IN | PL/SQL RECORD |

#### `PKG_PATRIMONIO`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
