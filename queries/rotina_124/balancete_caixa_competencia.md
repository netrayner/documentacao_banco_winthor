# 🧾 Rotina 124 — Balancete (Caixa vs Competência, Conta, Grupo e Centro de Custo)

Extraído do Statement Tracer da **Rotina 124 (Balancete)** — **100% parametrizado**, sem dados reais.

---

## 1. Regimes de Apuração

| Regime | Coluna de Data em `PCLANC` | Uso |
| :--- | :--- | :--- |
| **Regime de Caixa** | `PCLANC.DTPAG` (com `DTPAG IS NOT NULL`) | Fluxo efetivamente pago/recebido no período |
| **Regime de Competência** | `PCLANC.DTCOMPETENCIA` (ou `DTLANC`/`DTVENC` conforme parâmetro) | Despesas/receitas pertencentes ao mês de origem |

---

## 2. Eixos de Agrupamento Suportados

- **Por Conta:** `PCLANC.CODCONTA = PCCONTA.CODCONTA`
- **Por Grupo:** `PCCONTA.GRUPOCONTA = PCGRUPO.CODGRUPO`
- **Por Centro de Custo Analítico:** `PCRATEIOCENTROCUSTO` / `PCCENTROCUSTO` (rateio de `PCLANC.RECNUM`)

---

## 3. Query Modelo — Balancete por Grupo e Conta (Caixa vs Competência)

```sql
SELECT
    g.CODGRUPO,
    g.GRUPO,
    c.CODCONTA,
    c.CONTA,
    SUM(NVL(l.VALOR, 0)) AS VLTOTAL
FROM PCLANC l
INNER JOIN PCCONTA c
    ON c.CODCONTA = l.CODCONTA
LEFT JOIN PCGRUPO g
    ON g.CODGRUPO = c.GRUPOCONTA
WHERE l.CODFILIAL = :CODFILIAL
  AND l.DTCANCEL IS NULL
  -- Regime de Caixa:
  AND l.DTPAG BETWEEN :DTINI AND :DTFIM
  -- Para Regime de Competência, substitua a linha acima por:
  -- AND l.DTCOMPETENCIA BETWEEN :DTINI AND :DTFIM
GROUP BY
    g.CODGRUPO,
    g.GRUPO,
    c.CODCONTA,
    c.CONTA
ORDER BY
    g.CODGRUPO,
    c.CODCONTA;
```

> **Dica:** para replicar exatamente o DRE/Balancete gerencial da Rotina 124, confira também `PCAUXLAN` (contas auxiliares) e `CODROTINABAIXA` em `PCLANC` para filtrar estornos/transferências entre contas.

---

## 4. Fórmula Gerencial da Tela 124 e Flags Principais

- **Faturamento líquido:** `Faturamento bruto - Devoluções de cliente - Devoluções avulsas + Outros faturamentos`
- **Saldo bruto:** `Faturamento líquido - CMV` (considerando `CMV devolução` e `CMV devol. avulsa`)
- **Principais filtros/flags da tela:**
  - Regime de apuração: **Caixa** vs **Competência**
  - *Não considerar desp./receitas ref. verbas de fornecedores*
  - *Incluir T.V. 10* / *Incluir devolução TV8*
  - *Incluir saldos de verbas*
  - *Desconsiderar lançamentos de adiantamento a fornecedor*
  - *Desconsiderar valores de beneficiamento*
  - *Considerar títulos baixados 100% desconto*
  - *Exibir grupos/contas sem movimento* / *Vl. Lucro / Venda líquida*
