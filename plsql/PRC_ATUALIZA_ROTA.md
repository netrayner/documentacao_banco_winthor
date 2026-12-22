# ⚙️ PROCEDURE: PRC_ATUALIZA_ROTA

**Tabelas `PC*` referenciadas:** [PCMOTNAOCOMPRA](../tables/compras/PCMOTNAOCOMPRA.md), [PCMOTVISITA](../tables/vendas/PCMOTVISITA.md), [PCMOVROTACLI](../tables/vendas/PCMOVROTACLI.md), [PCPEDC](../tables/vendas/PCPEDC.md), [PCROTACLI](../tables/vendas/PCROTACLI.md), [PCVISITA](../tables/vendas/PCVISITA.md)

### Assinaturas e Parâmetros

#### `PRC_ATUALIZA_ROTA`

| Pos | Parâmetro | Direção | Tipo |
| --- | --- | --- | --- |
| 1 | P_UTILIZAROTEIRIZACAO | IN | VARCHAR2 |
| 2 | P_ATUALIZAROTANOMOMENTOVENDA | IN | VARCHAR2 |
| 3 | P_CODCLI | IN | NUMBER |
| 4 | P_CODUSUR | IN | NUMBER |
| 5 | P_TIPO | IN | VARCHAR2 |
| 6 | P_NUMPED | IN | NUMBER |
| 7 | P_DATA | IN | DATE |
| 8 | P_CODROTA | IN | NUMBER |
| 9 | P_CODVISITA | IN | NUMBER |
| 10 | P_CODMOTIVOVIS | IN | NUMBER |
| 11 | P_MENSAGEM | OUT | VARCHAR2 |
| 12 | P_JUSTVALIDA | OUT | PL/SQL BOOLEAN |

---
*Documentação gerada automaticamente.*
