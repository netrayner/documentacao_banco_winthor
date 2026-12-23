# 📊 Rotina 1464 — Query Modelo de Faturamento (Tipo 16)

Base oficial extraída do Statement Tracer da **Rotina 1464** (Modelo **16 — Supervisor / RCA / Ramo / Cliente / Produto**), **100% parametrizada** e sem dados reais de cliente, filial ou período.

> **Por que esta query é referência:** traz os joins canônicos e **todos os filtros oficiais do WinThor** para calcular faturamento líquido, clientes ativos e vendedores corretamente (evitando duplicidade, cancelamentos, simples remessa e operações fora de faturamento).

---

## 1. Regras e Filtros Oficiais da Rotina 1464

| Regra | Expressão SQL |
| :--- | :--- |
| **Join Movimento × NF Saída** | `PCMOV.NUMTRANSVENDA = PCNFSAID.NUMTRANSVENDA AND PCMOV.CODFILIAL = PCNFSAID.CODFILIAL` |
| **Complemento do Item** | `PCMOV.NUMTRANSITEM = PCMOVCOMPLE.NUMTRANSITEM(+)` |
| **RCA efetivo** | `NVL(PCMOV.CODUSUR, PCNFSAID.CODUSUR)` |
| **Supervisor efetivo** | `NVL(PCMOVCOMPLE.CODSUPERVISOR, PCNFSAID.CODSUPERVISOR)` |
| **Excluir canceladas** | `PCNFSAID.DTCANCEL IS NULL` |
| **Excluir operações não-venda** | `PCMOV.CODOPER NOT IN ('SR', 'SO')` |
| **Excluir tipos de venda não-faturamento** | `NVL(PCNFSAID.TIPOVENDA, 'X') NOT IN ('SR', 'DF')` |
| **Excluir CFOPs internos/remessa** | `PCNFSAID.CODFISCAL NOT IN (522, 622, 722, 532, 632, 732)` |
| **Excluir condições não-venda** | `PCNFSAID.CONDVENDA NOT IN (4, 8, 10, 13, 20, 98, 99)` |
| **Filtro de período (usa índice!)** | `PCMOV.DTMOV BETWEEN :DTINI AND :DTFIM` **e** `PCNFSAID.DTSAIDA BETWEEN :DTINI AND :DTFIM` |
| **Permissões `PCLIB`** | `CODTABELA = 1` (Filial), `CODTABELA = 2` (Departamento), `CODTABELA = 3` (Fornecedor) |

---

## 2. Query Base Parametrizada (Clientes Ativos / Base de Faturamento)

```sql
SELECT
    COUNT(DISTINCT VENDAS.CODCLI) AS QTCLIATIVOS
FROM (
    SELECT
        PCNFSAID.CODCLI,
        PCATIVI.RAMO,
        PCATIVI.CODATIV,
        PCMOV.CODPROD,
        NVL(PCMOV.CODUSUR, PCNFSAID.CODUSUR) AS CODUSUR,
        NVL(PCMOVCOMPLE.CODSUPERVISOR, PCNFSAID.CODSUPERVISOR) AS CODSUPERVISOR
    FROM PCNFSAID
    INNER JOIN PCMOV
        ON PCMOV.NUMTRANSVENDA = PCNFSAID.NUMTRANSVENDA
       AND PCMOV.CODFILIAL     = PCNFSAID.CODFILIAL
    INNER JOIN PCPRODUT
        ON PCMOV.CODPROD = PCPRODUT.CODPROD
    INNER JOIN PCCLIENT
        ON PCMOV.CODCLI = PCCLIENT.CODCLI
    INNER JOIN PCFORNEC
        ON PCFORNEC.CODFORNEC = PCPRODUT.CODFORNEC
    INNER JOIN PCUSUARI
        ON NVL(PCMOV.CODUSUR, PCNFSAID.CODUSUR) = PCUSUARI.CODUSUR
    INNER JOIN PCPLPAG
        ON PCNFSAID.CODPLPAG = PCPLPAG.CODPLPAG
    LEFT JOIN PCPRACA
        ON PCNFSAID.CODPRACA = PCPRACA.CODPRACA
    LEFT JOIN PCROTAEXP
        ON PCPRACA.ROTA = PCROTAEXP.CODROTA
    LEFT JOIN PCATIVI
        ON PCATIVI.CODATIV = PCCLIENT.CODATV1
    LEFT JOIN PCDEPTO
        ON PCPRODUT.CODEPTO = PCDEPTO.CODEPTO
    LEFT JOIN PCSECAO
        ON PCPRODUT.CODSEC = PCSECAO.CODSEC
    LEFT JOIN PCMARCA
        ON PCPRODUT.CODMARCA = PCMARCA.CODMARCA
    LEFT JOIN PCCIDADE
        ON PCCLIENT.CODCIDADE = PCCIDADE.CODCIDADE
    LEFT JOIN PCPEDC
        ON PCNFSAID.NUMPED = PCPEDC.NUMPED
    LEFT JOIN PCMOVCOMPLE
        ON PCMOV.NUMTRANSITEM = PCMOVCOMPLE.NUMTRANSITEM
    WHERE PCMOV.DTMOV BETWEEN :DTINI AND :DTFIM
      AND PCNFSAID.DTSAIDA BETWEEN :DTINI AND :DTFIM
      AND PCMOV.CODFILIAL = :CODFILIAL
      AND PCNFSAID.CODFILIAL = :CODFILIAL
      AND PCNFSAID.DTCANCEL IS NULL
      AND PCMOV.CODOPER NOT IN ('SR', 'SO')
      AND NVL(PCNFSAID.TIPOVENDA, 'X') NOT IN ('SR', 'DF')
      AND PCNFSAID.CODFISCAL NOT IN (522, 622, 722, 532, 632, 732)
      AND PCNFSAID.CONDVENDA NOT IN (4, 8, 10, 13, 20, 98, 99)
) VENDAS;
```

---

## 3. Modelos da Rotina 1464 que Podem Ser Gerados com Esta Base

Basta ajustar o `SELECT` e `GROUP BY` sobre a subquery acima:
- **1** Cliente | **2** Cliente Principal | **3** Fornecedor | **4** Produto | **5** RCA
- **6** Supervisor / RCA / Produto | **7** Supervisor / RCA / Cliente | **8** Depto / Seção / Produto
- **9** Seção | **10** Departamento | **11** Supervisor / RCA (Sintético) | **12** Cliente / Produto
- **13** Supervisor | **14** Prazo | **15** Supervisor / RCA (Analítico)
- **16** Supervisor / RCA / Ramo / Cliente / Produto | **17** Supervisor / RCA / Depto
- **18** Supervisor / RCA / Cliente / Pedidos | **19** Praça | **20** Supervisor / RCA / Depto / Seção
- **21** Supervisor / RCA / Fornecedor | **22** Gerente / Supervisor / RCA | **23** Ramo de Atividade
- **24** UF | **25** UF / Município | **26** Filial | **27** Filial / Supervisor | **28** Filial / Supervisor / RCA | **29** Filial / Produto
