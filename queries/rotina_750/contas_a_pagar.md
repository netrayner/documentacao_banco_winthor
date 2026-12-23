# 💸 Rotina 750 — Consultar/Alterar Título a Pagar (`PCLANC`)

Extraído da **Rotina 750** — **100% parametrizado**, sem dados reais.

---

## 1. Filtros Principais da Tela 750

- **Períodos:**
  - Lançamento (`PCLANC.DTLANC`)
  - Vencimento (`PCLANC.DTVENC`)
  - Competência (`PCLANC.DTCOMPETENCIA`)
  - Compensação (`PCLANC.DTCOMPENSACAO`)
  - Emissão (`PCLANC.DTEMISSAO`)
  - Envio Banco API
- **Tipo de Parceiro (`PCLANC.TIPOPARCEIRO`):**
  - `Fornecedor` (`PCFORNEC`), `Cliente` (`PCCLIENT`), `RCA` (`PCUSUARI`), `Motorista` (`PCEMPR`), `Colaborador` (`PCEMPR`), `Outro`
- **Chaves de rastreio:**
  - `RECNUM` (Num. Lançamento), `NUMTRANSENT`, `NUMTRANS`, `NUMBORDERO`, `NUMCHEQUE`, `NUMNOTA`, `NUMNOTADEV`, `NUMVERBA`, `NUMNEGOCIACAO`
- **Classificações e atributos:**
  - `CODFILIAL`, `CODCONTA` (`PCCONTA`), `Centro de Custo` / `Rateio`, `HISTORICO`, `LOCALIZACAO`, `VALOR`, `VPAGO`, *Boleto*, *Lançamentos*, *Tipo*, *Status envio Banco API*, *Suplementação orçamentária*

---

## 2. Query Modelo — Consulta de Títulos a Pagar

```sql
SELECT
    l.RECNUM,
    l.CODFILIAL,
    l.TIPOPARCEIRO,
    l.CODFORNEC,
    l.CODCONTA,
    c.CONTA,
    l.DTLANC,
    l.DTVENC,
    l.DTPAG,
    l.VALOR,
    l.VPAGO,
    l.NUMNOTA,
    l.NUMTRANSENT,
    l.HISTORICO
FROM PCLANC l
LEFT JOIN PCCONTA c ON c.CODCONTA = l.CODCONTA
WHERE l.CODFILIAL = :CODFILIAL
  AND l.DTCANCEL IS NULL
  AND l.DTVENC BETWEEN :DTINI AND :DTFIM
ORDER BY l.DTVENC, l.RECNUM;
```
