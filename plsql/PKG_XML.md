# ⚙️ PACKAGE: PKG_XML

**Tabelas `PC*` referenciadas:** [PCCODFABRICA](../tables/outros/PCCODFABRICA.md), [PCFILIAL](../tables/core/PCFILIAL.md), [PCFORNEC](../tables/core/PCFORNEC.md), [PCMOVPREENT](../tables/outros/PCMOVPREENT.md), [PCNFENTPREENT](../tables/fiscal/PCNFENTPREENT.md), [PCNFENTXML](../tables/compras/PCNFENTXML.md), [PCPRODUT](../tables/core/PCPRODUT.md), [PCXMLEAN](../tables/fiscal/PCXMLEAN.md)

### Comentários do Código (Oracle)

```text
Executar no terminal antes de chamar no terminal.
ALTER SESSION SET NLS_DATE_FORMAT = 'DD/MM/YYYY';
ALTER SESSION SET NLS_NUMERIC_CHARACTERS = '.,';
Modo de Usar. Deve existir o xml na tabela PCNFENTXML.
SELECT V.* FROM TABLE(PKG_XML.LER_CABECALHO(:CHAVENFE)) V
SELECT V.* FROM TABLE(PKG_XML.LER_ITENS(:CHAVENFE)) V
SELECT V.* FROM TABLE(PKG_XML.LER_PARCELAS(:CHAVENFE)) V
```

### Assinaturas e Parâmetros

#### `LER_CABECALHO`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | SCHAVENFE | IN | VARCHAR2 |

#### `LER_ITENS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | SCHAVENFE | IN | VARCHAR2 |

#### `LER_PARCELAS`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 0 | (RETORNO) | OUT | TABLE |
| 1 | SCHAVENFE | IN | VARCHAR2 |

#### `PKG_XML`

*Sem parâmetros.*

---
*Documentação gerada automaticamente.*
