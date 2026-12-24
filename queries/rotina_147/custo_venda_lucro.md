# 💰 Rotina 147 — Custo / Venda / Lucro (Drill-Down Comercial)

Extraído da **Rotina 147** (com abas **Departamento → Seção → Categoria → Produto → Venda → Lucro**, além de **Fornecedor**, **Comprador** e **Distribuição**) — **100% parametrizado**, sem dados reais.

---

## 1. Hierarquia de Drill-Down da Rotina 147

```text
Departamento (PCDEPTO.CODEPTO)
  └── Seção (PCSECAO.CODSEC)
        └── Categoria (PCCATEGORIA.CODCATEGORIA)
              └── Produto (PCPRODUT.CODPROD)
                    └── Venda / NF (PCNFSAID.NUMTRANSVENDA / PCMOV)
                          └── Detalhe: Preço de Venda -> Custos -> Lucro Líquido
```

**Outras visões nativas (abas):**
- *Por fornecedor* (`PCFORNEC`)
- *Por comprador* (`PCEMPR` / `PCPRODUT.CODCOMPRADOR`)
- *Por distribuição*

---

## 2. Filtros e Opções da Tela 147

- **Critérios de pesquisa:** `CODFILIAL`, *Período de faturamento*, `CODEPTO`, `CODFORNEC`, `CODCOMPRADOR`, *Classe de produto*
- **Flags:** *Somente c/ movimentação*, *Considerar estoque > 0*, *Considerar valores antes da apl. verba*
- **Tipos de relatório:** *Classificação ABC*, *Analítico agrupado por depto./seção*, *Analítico agrupado por comprador*, *Prev. Diária por departamento*, *Prev. Diária por comprador*
- **Ordenação:** Código, Descrição, Valor venda mês, Valor venda dia, `%MC mês`, Valor estoque, Classe produto, `%Lucro mês`
- **Deduções:** opção *Deduzir* (ex.: devoluções, impostos/ST conforme seleção).
