# 📊 Rotina 105 — Posição do Estoque (`PCEST` / `PCPRODUT` / `PCTABPR`)

Extraído da **Rotina 105** — **100% parametrizado**, sem nomes de fornecedor, filial ou região reais.

---

## 1. Filtros da Tela 105

- **Dimensões:** `CODFILIAL`, `NUMREGIAO`, `CODFORNEC` (e *Fornec. principal* / *Revenda*), `CODCOMPRADOR`, `CODEPTO`, `CODSEC`, `CODPROD`, `CODMARCA`, *Linha do produto*, *Cód. tribut.*
- **Classificações:** *Classe venda*, *Classe* (*Somente produto sem classe*, *Incluir produto sem classe*)
- **Flags:** *Incluir produtos excluídos*, *Listar somente produtos proibidos para venda*, *Nº de casas decimais no custo*

---

## 2. Query Modelo — Posição de Estoque por Filial

```sql
SELECT
    e.CODFILIAL,
    e.CODPROD,
    p.DESCRICAO,
    p.CODFORNEC,
    p.CODEPTO,
    p.CODSEC,
    p.CODMARCA,
    e.QTESTGER,
    e.QTRESERV,
    e.QTBLOQUEADA,
    e.QTPEDIDA,
    (NVL(e.QTESTGER, 0) - NVL(e.QTRESERV, 0) - NVL(e.QTBLOQUEADA, 0)) AS QTESTDISP,
    e.CUSTOFIN,
    e.CUSTOREAL,
    e.CUSTOULTENT,
    e.DTULTENT
FROM PCEST e
INNER JOIN PCPRODUT p ON p.CODPROD = e.CODPROD
WHERE e.CODFILIAL = :CODFILIAL
  AND p.DTEXCLUSAO IS NULL
ORDER BY e.CODPROD;
```
