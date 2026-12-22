# ⚙️ PROCEDURE: P_GERA_ULT_ENT_FILIAL_ORIGEM

**Tabelas `PC*` referenciadas:** [PCMOV](../tables/vendas/PCMOV.md), [PCMOVCOMPLE](../tables/vendas/PCMOVCOMPLE.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCNFSAID](../tables/vendas/PCNFSAID.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCUEPSSAIDUE](../tables/outros/PCUEPSSAIDUE.md), [PCUEPSSALDOENT](../tables/financeiro/PCUEPSSALDOENT.md), [PCUEPSSALDOSAID](../tables/financeiro/PCUEPSSALDOSAID.md)

### Comentários do Código (Oracle)

```text
PROCEDURE RESPONSAVEL POR BUSCAR E ATUALIZAR OS DADOS DA FILIAL DE ORIGEM REFERENTE AO PROCESSO DO UEPS
SEMPRE QUE O UEPS FOR PROCESSADOS E A FLAG "Relacionar a última Entrada da Filial Origem a Última Entrada da Filial. "
DA TELA DE GERAÇÃO DO UEPS (1074) ESTIVER MARCADA
INICIO CURSORES--------------------
CURSOR RESPONSÁVEL POR BUSCAR OS PRODUTOS QUE FORAM PROCESSADOS NO UEPS CONTA CORRENTE
CURSOR RESPONSÁVEL POR BUSCAR OS PRODUTOS QUE FORAM PROCESSADOS NO UEPS ÚLTIMA ENTRADA
```

### Assinaturas e Parâmetros

#### `P_GERA_ULT_ENT_FILIAL_ORIGEM`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PCODFILIAL | IN | VARCHAR2 |
| 2 | PCODFILIAL_ORIGEM | IN | VARCHAR2 |
| 3 | PDATAINICIO | IN | DATE |
| 4 | PDATAFIM | IN | DATE |
| 5 | PCODPROD | IN | NUMBER |
| 6 | PTIPO_UEPS | IN | VARCHAR2 |

---
*Documentação gerada automaticamente.*
