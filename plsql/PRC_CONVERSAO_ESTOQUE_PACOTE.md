# ⚙️ PROCEDURE: PRC_CONVERSAO_ESTOQUE_PACOTE

**Tabelas `PC*` referenciadas:** [PCCONSUM](../PCCONSUM.md), [PCEST](../PCEST.md), [PCFILIAL](../PCFILIAL.md), [PCLOTE](../PCLOTE.md), [PCMOV](../PCMOV.md), [PCPAIFILHO](../PCPAIFILHO.md), [PCPRODUT](../PCPRODUT.md)

### Comentários do Código (Oracle)

```text
---------- --------------------------------------------------------------------------------------
Parametros do Sisgtema
vsusawms                       pcconsum.usawms%type;
Dados do Produto
Dados do Estoque do Produto na menor unidade de venda do produto
```

### Assinaturas e Parâmetros

#### `PRC_CONVERSAO_ESTOQUE_PACOTE`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_CONDVENDA | IN | NUMBER |
| 2 | P_CODFILIAL | IN | VARCHAR2 |
| 3 | P_CODPROD | IN | NUMBER |
| 4 | P_QTSOLICITADA | IN | NUMBER |
| 5 | P_MENSAGEM | OUT | VARCHAR2 |
| 6 | P_NUMPED | IN | NUMBER |
| 7 | P_CODFUNC | IN | NUMBER |

---
*Documentação gerada automaticamente.*
