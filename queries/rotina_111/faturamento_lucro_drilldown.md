# 📈 Rotina 111 — Análise de Vendas, Devolução e Lucro (Drill-Down)

Extraído do Statement Tracer da **Rotina 111** (hierarquia **Supervisor → RCA → Cliente → Pedido → Produto**, deduzindo devolução e ST, com cálculo de `Lucro / Venda Líquida`) — **100% parametrizado**, sem dados reais.

---

## 1. Hierarquia de Drill-Down da Rotina 111

```text
Supervisor (PCSUPERV.CODSUPERVISOR)
  └── RCA (PCUSUARI.CODUSUR)
        └── Cliente (PCCLIENT.CODCLI)
              └── Pedido (PCPEDC.NUMPED)
                    └── Produto (PCPEDI.CODPROD / PCPRODUT.DESCRICAO)
```

---

## 2. Fórmulas de Referência (Dedução de Devolução, ST e Margem)

- **Venda Líquida (sem ST e devolução):** `SUM(VLVENDA) - SUM(VLDEVOLUCAO) - SUM(VLST)`
- **Lucro Líquido (`VLLUCRO`):** `Venda Líquida - Custo Líquido (VLCUSTOFIN / VLCUSTOREAL)`
- **% Lucro / Venda Líquida:**
  ```sql
  CASE WHEN NVL(VLVENDA_LIQ, 0) > 0
       THEN ROUND((VLLUCRO / VLVENDA_LIQ) * 100, 2)
       ELSE 0
  END AS PERCLUCRO
  ```

> **Dica:** para replicar o cálculo exato de faturamento líquido da empresa fora do ERP, combine a base de filtros oficiais da [Rotina 1464](../rotina_1464/modelo_16_faturamento.md) com a dedução de devoluções (`PCESTCOM` / `PCNFENT` / `PCMOV` com `CODOPER = 'ED'`) e ST (`VLST`).
