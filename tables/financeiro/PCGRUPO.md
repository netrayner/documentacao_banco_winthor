# 📊 Tabela: PCGRUPO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODGRUPO | NUMBER(4,0) | Código | CHAVE PRIMÁRIA (PK) | — |
| GRUPO | VARCHAR2(40) | Nome do grupo | OPERACIONAL | — |
| RESTRINGIRNOBALANCETE | VARCHAR2(1) | Campo que define a restricao de apresentacao do grupo de conta no balancete (rotina 124) | OPERACIONAL | — |
| USACONTACONTABIL | VARCHAR2(1) | Campo que define se será obrigatório informar conta contábil na criação da conta. | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Ligação com contas:** `PCGRUPO.CODGRUPO = PCCONTA.GRUPOCONTA`.
- **Regras de DRE / Balancete (Rotinas 124 e 125):**
  - Grupos `100` e `>= 990` representam linhas sintéticas/totalizadoras (ex.: `990` Total de Despesas).
  - Grupo `250` concentra verbas/receitas comerciais que abatem o saldo na conciliação da Rotina 125 quando preservado o sinal algébrico.
  - Grupo `800` requer atenção na DRE para evitar dupla contagem com totalizadores da `PCAUXLAN`.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
