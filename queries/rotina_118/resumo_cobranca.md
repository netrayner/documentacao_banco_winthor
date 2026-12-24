# 📞 Rotina 118 — Resumo de Cobrança (`PCCLIENT` / Crédito & Bloqueios)

Extraído da **Rotina 118 (Resumo de Cobrança)** — **100% parametrizado**, sem valores, datas, região, empresa ou usuário real.

---

## 1. Filtros da Tela 118

- **Período:** `:DTINI` a `:DTFIM`
- **Região:** `NUMREGIAO` (`PCREGIAO`)

---

## 2. Indicadores Monitorados (KPIs de Crédito e Cobrança)

1. **Posição Atual de Clientes Bloqueados:** total de clientes bloqueados agrupado por **Motivo de Bloqueio** (ex.: bloqueio automático por título atrasado, bloqueio manual, SEFAZ).
2. **Movimentação de Bloqueios no Período:**
   - Qtd. de Clientes **Bloqueados**
   - Qtd. de Clientes **Desbloqueados**
3. **Cadastros e Recadastros:**
   - Qtd. de Clientes **Recadastrados** (e quantos **não tiveram compras** no período)
   - Qtd. de Clientes **Cadastrados** (e quantos **não tiveram compras** no período)
4. **Alterações de Limite de Crédito:**
   - Qtd. de Clientes que tiveram **Limite Alterado**
   - `Total Limite Crédito Anterior` vs `Total Limite Crédito Atual`
5. **Contatos de Cobrança:**
   - `Qtd. de Clientes Contatados`
   - `Qtd. de Contatos Efetuados`

---

## 3. Query Base — Posição Atual de Clientes Bloqueados

```sql
SELECT
    c.CODCLI,
    c.CLIENTE,
    c.BLOQUEIO,
    c.DTBLOQ,
    c.LIMCRED,
    c.CODUSUR1 AS CODUSUR
FROM PCCLIENT c
WHERE c.DTEXCLUSAO IS NULL
  AND c.BLOQUEIO = 'S'
ORDER BY c.DTBLOQ DESC, c.CODCLI;
```
