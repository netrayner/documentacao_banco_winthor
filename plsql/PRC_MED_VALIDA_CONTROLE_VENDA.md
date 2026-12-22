# ⚙️ PROCEDURE: PRC_MED_VALIDA_CONTROLE_VENDA

**Tabelas `PC*` referenciadas:** [PCCLICONTROLEVENDA](../tables/vendas/PCCLICONTROLEVENDA.md), [PCCLIENT](../tables/core/PCCLIENT.md), [PCMOV](../tables/vendas/PCMOV.md), [PCNFENT](../tables/compras/PCNFENT.md), [PCPEDI](../tables/vendas/PCPEDI.md), [PCPRODCONTROLEVENDA](../tables/vendas/PCPRODCONTROLEVENDA.md), [PCTIPOCONTROLEVENDA](../tables/vendas/PCTIPOCONTROLEVENDA.md), [PCTIPOCONTROLEVENDATIPOCLIMED](../tables/vendas/PCTIPOCONTROLEVENDATIPOCLIMED.md)

### Comentários do Código (Oracle)

```text
Array para receber os dados dos Tipos de Controle de Venda do Cliente
Variáveis para identificar se o Cliente pode Comprar o Produto
Variável para receber o total de venda no mês
Segmento do Cliente
Função para obter o Total de Venda no Mês
```

### Assinaturas e Parâmetros

#### `PRC_MED_VALIDA_CONTROLE_VENDA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | PI_VTIPOCHAMADA | IN | VARCHAR2 |
| 2 | PI_NCODCLI | IN | NUMBER |
| 3 | PI_VTIPOFJ | IN | VARCHAR2 |
| 4 | PI_NCODPROD | IN | NUMBER |
| 5 | PI_NQTDEVENDA | IN | NUMBER |
| 6 | PI_NNUMPED | IN | NUMBER |
| 7 | PI_NNUMSEQ | IN | NUMBER |
| 8 | PO_VPODECOMPRARPRODUTO | OUT | VARCHAR2 |
| 9 | PO_VMOTIVONAOPODECOMPRAR | OUT | VARCHAR2 |
| 10 | PO_NQTDELIMITE | OUT | VARCHAR2 |

---
*Documentação gerada automaticamente.*
