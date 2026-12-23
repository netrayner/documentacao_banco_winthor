# 📤 Rotina 1008 — Manutenção de Nota Fiscal de Saída (`PCNFSAID` / `PCNFBASE` / `PCMOV`)

Extraído do Statement Tracer da **Rotina 1008** (incluindo consulta de **vendas** e **devolução a fornecedor**) — **100% parametrizado**, sem dados reais.

---

## 1. Tabelas Centrais da Rotina 1008

- **`PCNFSAID`:** cabeçalho da nota fiscal de saída (vendas, transferências, devoluções a fornecedor).
- **`PCNFBASE`:** bases de cálculo e apuração fiscal (ICMS, ST, IPI, PIS/COFINS, IBS/CBS) por `NUMTRANSVENDA`.
- **`PCMOV`:** itens movimentados ligados por `NUMTRANSVENDA`.
- **Diferenciação de documentos:**
  - **Canceladas:** `PCNFSAID.DTCANCEL IS NOT NULL` (para análises válidas, use `DTCANCEL IS NULL`).
  - **Devolução a fornecedor:** notas de saída vinculadas a fornecedor (`CODFORNEC` / `TIPOVENDA` / `CONDVENDA`).
  - **Espécie (`PCNFSAID.ESPECIE`):** diferencia NF-e, NFC-e, nota de serviço, etc.

---

## 2. Query Modelo — Notas Fiscais de Saída

```sql
SELECT
    s.NUMTRANSVENDA,
    s.CODFILIAL,
    s.NUMNOTA,
    s.SERIE,
    s.ESPECIE,
    s.DTSAIDA,
    s.DTCANCEL,
    s.TIPOVENDA,
    s.CONDVENDA,
    s.CODCLI,
    c.CLIENTE,
    s.CODFORNEC,
    s.VLTOTAL,
    s.CHAVENFE
FROM PCNFSAID s
LEFT JOIN PCCLIENT c ON c.CODCLI = s.CODCLI
WHERE s.CODFILIAL = :CODFILIAL
  AND s.DTSAIDA BETWEEN :DTINI AND :DTFIM
  -- Para desconsiderar canceladas:
  AND s.DTCANCEL IS NULL
ORDER BY s.DTSAIDA DESC, s.NUMTRANSVENDA DESC;
```
