# 📦 Rotina 103 — ABC de Excesso de Estoque (`PCEST` / `PCPRODUT`)

Extraído da **Rotina 103** — **100% parametrizado**, sem dados reais.

---

## 1. Filtros e Flags da Tela 103

- **Dimensões:** `CODFILIAL`, `CODFORNEC`, `CODCOMPRADOR`, `CODEPTO`, `CODSEC`, `NUMREGIAO`, `CODMARCA`, `Classe`, `Classe venda`, `Período últ. entrada`
- **Regras de cálculo:**
  - *Qt. vezes est. ideal* / *Intervalo est. dias*
  - *Trazer itens cadastrados últ. 90 dias*
  - *Consolidar estoque pelo produto master* / *Consolidar estoque por produto*
  - *Desconsiderar consumo interno*
  - *Obs:* Ativos / Fora de linha / Todos
- **Indicadores:** `Qt.Est.Disp.`, `Giro Dia`, `Est.Dia`, `Qtde. / Vl. Excesso C.Fin`, `Vl. Excesso P.Venda`, `% Part.`, `Qtde. Ideal`, `Dt.Ult.Ent.`, `Qt.Ult.Ent.`, venda média trimestral (`Méd.Tri.Mês`), `Qt.venda perdida`.

---

## 2. Query Modelo — Posição Base para Análise de Excesso

```sql
SELECT
    e.CODFILIAL,
    e.CODPROD,
    p.DESCRICAO,
    p.EMBALAGEM,
    e.QTESTGER,
    (NVL(e.QTESTGER, 0) - NVL(e.QTRESERV, 0) - NVL(e.QTBLOQUEADA, 0)) AS QTESTDISP,
    e.QTGIRODIA,
    e.CUSTOFIN,
    e.DTULTENT,
    e.QTULTENT,
    p.CODEPTO,
    p.CODSEC,
    p.CODFORNEC,
    p.CODMARCA
FROM PCEST e
INNER JOIN PCPRODUT p ON p.CODPROD = e.CODPROD
WHERE e.CODFILIAL = :CODFILIAL
  AND (NVL(e.QTESTGER, 0) - NVL(e.QTRESERV, 0) - NVL(e.QTBLOQUEADA, 0)) > 0
ORDER BY QTESTDISP * NVL(e.CUSTOFIN, 0) DESC;
```
