# 🧾 Rotina 1007 — Manutenção de Nota Fiscal de Entrada (`PCNFENT` / `PCNFBASE` / `PCMOV`)

Extraído do Statement Tracer da **Rotina 1007** (incluindo consulta de notas normais, **nota cancelada** e **nota de serviço**) — **100% parametrizado**, sem dados reais.

---

## 1. Tabelas Centrais da Rotina 1007

- **`PCNFENT`:** cabeçalho da nota fiscal de entrada (normal, serviço, devolução, cancelada).
- **`PCNFBASE`:** bases de cálculo e apuração fiscal (ICMS, ST, IPI, PIS/COFINS, IBS/CBS) por `NUMTRANSENT`.
- **`PCMOV`:** itens movimentados ligados por `NUMTRANSENT`.
- **Diferenciação de documentos:**
  - **Canceladas:** `PCNFENT.DTCANCEL IS NOT NULL` (para análises válidas, use `DTCANCEL IS NULL`).
  - **Espécie (`PCNFENT.ESPECIE`):** diferencia NF de mercadoria (`NF`/`NFE`), nota de serviço (`NS`/`NFS`), conhecimento de frete (`CT`/`CTE`), etc.

---

## 2. Query Modelo — Notas Fiscais de Entrada e Bases Fiscais

```sql
SELECT
    e.NUMTRANSENT,
    e.CODFILIAL,
    e.NUMNOTA,
    e.SERIE,
    e.ESPECIE,
    e.DTENT,
    e.DTEMISSAO,
    e.DTCANCEL,
    e.CODFORNEC,
    f.FORNECEDOR,
    e.VLTOTAL,
    e.CHAVENFE
FROM PCNFENT e
LEFT JOIN PCFORNEC f ON f.CODFORNEC = e.CODFORNEC
WHERE e.CODFILIAL = :CODFILIAL
  AND e.DTENT BETWEEN :DTINI AND :DTFIM
  -- Para desconsiderar canceladas:
  AND e.DTCANCEL IS NULL
ORDER BY e.DTENT DESC, e.NUMTRANSENT DESC;
```
