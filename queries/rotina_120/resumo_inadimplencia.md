# ⏰ Rotina 120 — Resumo de Inadimplência (`PCPREST`)

Extraído da **Rotina 120 (Resumo de Inadimplência)** — **100% parametrizado**, sem nomes de empresa, usuário ou datas reais.

---

## 1. Filtros e Flags da Tela 120

- **Períodos:** `DTVENC` (Vencimento), `DTEMISSAO` (Emissão), `Data Referência`, `Clientes Cadastrados no Período`
- **Dimensões:** `CODFILIAL`, `CODSUPERVISOR`, `CODUSUR` (RCA), `CODATV1` (Ramo de atividade), `CODCOB` (Cobrança), `UF`, `CODPRACA`
- **Faixa:** `Valor` (inicial / final)
- **Flags:** *Buscar Dados da Movimentação*, *Usa dias úteis*

---

## 2. Tipos de Relatório Suportados (14 visões)

- *por Supervisor* | *por Supervisor / RCA* | *por Classificação Cliente* | *por Ramo de Atividade*
- *por Cliente* | *por Data de Cadastro* | *por Valor* | *por Dias de Atraso*
- *por Plano Pagamento* | *por Cobrança* | *por Data de Vencimento* | *por U.F.*
- *por Praça* | *Grau Inadimplência por Supervisor*

---

## 3. Query Modelo — Títulos em Aberto / Vencidos (`PCPREST`)

```sql
SELECT
    p.CODFILIAL,
    p.CODSUPERVISOR,
    p.CODUSUR,
    p.CODCLI,
    c.CLIENTE,
    p.CODCOB,
    p.DUPLIC,
    p.PREST,
    p.DTEMISSAO,
    p.DTVENC,
    TRUNC(:DTREF) - TRUNC(p.DTVENC) AS DIAS_ATRASO,
    p.VALOR
FROM PCPREST p
INNER JOIN PCCLIENT c ON c.CODCLI = p.CODCLI
WHERE p.CODFILIAL = :CODFILIAL
  AND p.DTPAG IS NULL
  AND p.DTVENC BETWEEN :DTINI AND :DTFIM
  AND p.DTVENC < TRUNC(:DTREF)
ORDER BY p.DTVENC, p.CODCLI, p.DUPLIC, p.PREST;
```
