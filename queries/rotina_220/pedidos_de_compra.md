# 🛒 Rotina 220 — Pedidos de Compra (`PCPEDIDO` / `PCITEM`)

Extraído do Statement Tracer da **Rotina 220** — **100% parametrizado**, sem dados reais de fornecedor, filial ou pedido.

---

## 1. Fluxo de Gravação Observado na Rotina 220

- **Cabeçalho:** `PCPEDIDO` (`UPDATE PCPEDIDO SET ...`)
- **Itens:** `PCITEM` (`INSERT INTO PCITEM (...)` — 1 linha por item/produto do pedido de compra)
- **Relacionamentos principais:**
  - `PCPEDIDO.NUMPED = PCITEM.NUMPED`
  - `PCPEDIDO.CODFORNEC = PCFORNEC.CODFORNEC`
  - `PCITEM.CODPROD = PCPRODUT.CODPROD`
  - `PCPEDIDO.CODFILIAL = PCFILIAL.CODIGO`
  - **Pedidos bonificados:** autorreferência `PCPEDIDO PEDBONIF` ligada ao pedido principal quando aplicável.

---

## 2. Query Modelo — Pedidos de Compra e Itens

```sql
SELECT
    p.NUMPED,
    p.CODFILIAL,
    p.DTEMISSAO,
    p.CODFORNEC,
    f.FORNECEDOR,
    i.CODPROD,
    pr.DESCRICAO,
    i.QTPEDIDA,
    i.QTENTREGUE,
    (NVL(i.QTPEDIDA, 0) - NVL(i.QTENTREGUE, 0)) AS QTSALDO,
    i.PCOMPRA,
    p.VLTOTAL
FROM PCPEDIDO p
INNER JOIN PCITEM i
    ON i.NUMPED = p.NUMPED
INNER JOIN PCFORNEC f
    ON f.CODFORNEC = p.CODFORNEC
INNER JOIN PCPRODUT pr
    ON pr.CODPROD = i.CODPROD
WHERE p.CODFILIAL = :CODFILIAL
  AND p.DTEMISSAO BETWEEN :DTINI AND :DTFIM
ORDER BY p.DTEMISSAO DESC, p.NUMPED DESC, i.CODPROD;
```

> **Atenção:** nunca faça `INSERT`/`UPDATE` direto em `PCPEDIDO`/`PCITEM` em produção — utilize a Rotina 220 ou a API oficial para preservar cálculos de impostos, verbas e saldo a entregar.
