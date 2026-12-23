# 🔓 Rotina 336 — Liberação, Bloqueio e Consulta de Pedidos (`PCPEDC` / `PCPEDI`)

Extraído do Statement Tracer da **Rotina 336** — **100% parametrizado**, sem números de pedido, clientes ou dados reais.

---

## 1. Transições de Status (`POSICAO`)

### Bloqueio / Rebloqueio de Pedido
Quando um pedido é mantido ou colocado em bloqueio (`POSICAO = 'B'`), o WinThor atualiza **cabeçalho e itens**:

```sql
UPDATE PCPEDC
   SET POSICAO  = 'B',
       DTLIBERA = NULL
 WHERE NUMPED = :NUMPED;

UPDATE PCPEDI
   SET POSICAO = 'B'
 WHERE NUMPED = :NUMPED;
```

### Liberação de Pedido (Campos Atualizados em `PCPEDC`)
Na liberação bem-sucedida, a rotina grava auditoria de liberação e recalcula totais/custos:

- **Status e auditoria:** `POSICAO`, `DTLIBERA`, `CODFUNCLIBERA`, `HORALIBERA`, `MINUTOLIBERA`
- **Totais recalculados:** `NUMITENS`, `VLATEND`, `VLTOTAL`, `VLTABELA`, `TOTPESO`, `TOTVOLUME`
- **Custos recalculados:** `VLCUSTOREAL`, `VLCUSTOFIN`, `VLCUSTOREP`, `VLCUSTOCONT`
- **Condições/observações:** `CODCOB`, `OBS`, `OBS1`, `OBS2`, `OBSENTREGA1..3`
- **Manifesto:** `NUMNOTAMANIF`, `SERIEMANIF`, `ESPECIEMANIF`

> **Atenção:** nunca faça `UPDATE` direto em `PCPEDC`/`PCPEDI` em produção sem passar pela rotina/API oficial — o WinThor executa validações de crédito, margem, estoque reservado e triggers de auditoria. Use este mapa apenas para **diagnóstico, BI e SQL de consulta**.

---

## 2. Query de Consulta — Pedidos Bloqueados / Aguardando Liberação

```sql
SELECT
    p.NUMPED,
    p.CODFILIAL,
    p.DATA,
    p.POSICAO,
    p.CODCLI,
    c.CLIENTE,
    p.CODUSUR,
    u.NOME AS RCA,
    p.CODCOB,
    p.VLTOTAL,
    p.VLATEND,
    p.DTLIBERA,
    p.CODFUNCLIBERA,
    p.OBS,
    p.OBS1,
    p.OBS2
FROM PCPEDC p
INNER JOIN PCCLIENT c ON c.CODCLI = p.CODCLI
LEFT  JOIN PCUSUARI u ON u.CODUSUR = p.CODUSUR
WHERE p.DATA BETWEEN :DTINI AND :DTFIM
  AND p.CODFILIAL = :CODFILIAL
  AND p.DTCANCEL IS NULL
  AND p.POSICAO = 'B'
ORDER BY p.DATA DESC, p.NUMPED DESC;
```
