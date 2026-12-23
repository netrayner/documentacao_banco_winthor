# 📅 Rotina 125 — Balancete 12 Meses (`PCGRUPO` / `PCCONTA` / `PCLANC`)

Extraído da **Rotina 125 (Balancete 12 Meses)** — **100% parametrizado**, sem nomes de empresa, usuário ou valores reais.

---

## 1. Estrutura e Opções da Tela 125

- **Regimes de apuração:** **Caixa** vs **Competência**
- **Agrupamentos (abas):**
  - `Grupo Conta` (`PCGRUPO` → `PCCONTA`)
  - `Conta Master`
- **Principais flags:**
  - *Mostrar dados em % em relação a venda*
  - *Imprimir Vl. Orçamento/Mês* (com `Ano orç.`)
  - *Imprimir Total Saldo Final*
  - *Exibir o analítico das contas de investimentos*
  - *Exibir contas sem movimentação*
  - *Incluir transferências (TV 10)*
- **Indicadores calculados (Jan–Dez):**
  - `TOTAL ACUMULADO`
  - `MÉDIA MÊS`
  - `% SOBRE VENDA`

---

## 2. Query Modelo — Pivot Mensal (Jan–Dez) por Grupo e Conta

```sql
SELECT
    g.CODGRUPO,
    g.GRUPO,
    c.CODCONTA,
    c.CONTA,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 1  THEN NVL(l.VALOR, 0) ELSE 0 END) AS JAN,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 2  THEN NVL(l.VALOR, 0) ELSE 0 END) AS FEV,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 3  THEN NVL(l.VALOR, 0) ELSE 0 END) AS MAR,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 4  THEN NVL(l.VALOR, 0) ELSE 0 END) AS ABR,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 5  THEN NVL(l.VALOR, 0) ELSE 0 END) AS MAI,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 6  THEN NVL(l.VALOR, 0) ELSE 0 END) AS JUN,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 7  THEN NVL(l.VALOR, 0) ELSE 0 END) AS JUL,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 8  THEN NVL(l.VALOR, 0) ELSE 0 END) AS AGO,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 9  THEN NVL(l.VALOR, 0) ELSE 0 END) AS SETE,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 10 THEN NVL(l.VALOR, 0) ELSE 0 END) AS OUTU,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 11 THEN NVL(l.VALOR, 0) ELSE 0 END) AS NOV,
    SUM(CASE WHEN EXTRACT(MONTH FROM l.DTPAG) = 12 THEN NVL(l.VALOR, 0) ELSE 0 END) AS DEZ,
    SUM(NVL(l.VALOR, 0)) AS TOTAL_ACUMULADO,
    ROUND(SUM(NVL(l.VALOR, 0)) / 12, 2) AS MEDIA_MES
FROM PCLANC l
INNER JOIN PCCONTA c ON c.CODCONTA = l.CODCONTA
LEFT  JOIN PCGRUPO g ON g.CODGRUPO = c.GRUPOCONTA
WHERE l.CODFILIAL = :CODFILIAL
  AND l.DTCANCEL IS NULL
  AND EXTRACT(YEAR FROM l.DTPAG) = :ANO
  -- Para Regime de Competência, troque l.DTPAG por l.DTCOMPETENCIA
GROUP BY g.CODGRUPO, g.GRUPO, c.CODCONTA, c.CONTA
ORDER BY g.CODGRUPO, c.CODCONTA;
```
