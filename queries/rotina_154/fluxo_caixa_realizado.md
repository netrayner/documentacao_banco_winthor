# 💵 Rotina 154 — Fluxo de Caixa Realizado (`PCMOVCR` / `PCBANCO` / `PCLANC` / `PCPREST`)

Extraído da **Rotina 154 (Fluxo de Caixa Realizado)** — **100% parametrizado**, sem saldos, datas, empresa ou usuário real.

---

## 1. Equação Mestre do Fluxo de Caixa Realizado

```text
Saldo Final = Saldo Inicial
            + Mov. Entradas
            - Mov. Saídas
            + Mov. Crédito Cliente
            + Mov. Diversos
```

- **Saldo Inicial:** `Saldo atual - Saldo entre a data inicial do período até a data de emissão`
- **Saldo Acumulado (dia a dia):** `Saldo Inicial + SUM(Saldo Dia)` acumulado.

---

## 2. Filtros e Eixos da Tela 154

- **Tipo:** `Sintético` | `Analítico`
- **Totalização:** `Diária` | `Semanal`
- **Data final de evolução do fluxo:** `Data de emissão` | `Data final período`
- **Datas para comparação:** `Movimentação` | `Conciliação` | `Compensação`
- **Outros:** `Banco` (`PCBANCO`), `Filtrar todas as moedas`, `Período`

---

## 3. Composição das Colunas

- **Entradas:** `D/CHP`, `DNI`, `COBS`, `Vale`, `Outros`, `Créd. cliente ent.`, `Diversos ent.`, `Total Recebido`
- **Saídas:** `Fornecedor Rev. Merc.`, `Investimento`, `Adiantamento Fornec`, `Despesas - Receitas`, `Entradas` (estornos/ajustes), `Créd. cliente saída`, `Diversos saída`, `Total Pago`
- **Fechamento:** `Saldo Dia`, `Saldo Acumulado`

> **Dica:** para auditar divergências de estorno, o WinThor exibe dias com todos os valores zerados indicando que houve estornos de valores no período.
