# 📊 Tabela: PCCONTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTA | NUMBER(10,0) | Código da conta | CHAVE PRIMÁRIA (PK) | — |
| CONTA | VARCHAR2(40) | Nome da conta | OPERACIONAL | — |
| GRUPOCONTA | NUMBER(4,0) | Código do grupo | OPERACIONAL | — |
| CODCONTAMASTER | NUMBER(10,0) | Código da conta master | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Tipo de conta | OPERACIONAL | — |
| INVESTIMENTO | VARCHAR2(1) | Conta de investimento? | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Bonificação? | OPERACIONAL | — |
| VLORCAMES | NUMBER(14,2) | Valor do orçamento ao mês ¿ Utilize a rotina 755 para informar para o valor orçado do mês | OPERACIONAL | — |
| FIXAVARIAVEL | VARCHAR2(1) | Tipo fixa/variável | OPERACIONAL | — |
| GERAPROVLANCCONTAB | VARCHAR2(1) | Gerar provisão de lançamento contábil? | OPERACIONAL | — |
| CODCONTACONTRAPARTIDA | NUMBER(10,0) | Conta de contra-partida | OPERACIONAL | — |
| USARATEIOCENTROCUSTO | VARCHAR2(1) | Usa rateio por Centro de Custo? | OPERACIONAL | — |
| CODCENTROCUSTOPADRAO | NUMBER(10,0) | Código do Centro de Custo Padrão | OPERACIONAL | — |
| VERBA | VARCHAR2(1) | Conta contábil de verba. | OPERACIONAL | — |
| CONTACONTABIL | VARCHAR2(12) | Conta contábil | OPERACIONAL | — |
| CODEVENTOINTFOLHA | VARCHAR2(1000) | Cód. Evento folha - RM | OPERACIONAL | — |
| CODSECAOINTFOLHA | VARCHAR2(50) | Código da seção integração folha | OPERACIONAL | — |
| RESTRINGIRNOBALANCETE | VARCHAR2(1) | Campo que define a restricao de apresentacao da conta no balancete (rotina 124) | OPERACIONAL | — |
| UTILIZACENTROCUSTORESTRITO | VARCHAR2(2) | Indica se a conta utiliza restrição de centro de custo | OPERACIONAL | — |
| PRESTACAODECONTAS | VARCHAR2(1) | É conta de prestação de contas? | OPERACIONAL | — |

---

## 📌 Regras de Negócio e Boas Práticas SQL

- **Relacionamento com grupo de contas:** `LEFT JOIN PCGRUPO G ON G.CODGRUPO = C.GRUPOCONTA`.
- **Contas de investimento (Rotina 125):** identificadas estritamente por `PCCONTA.INVESTIMENTO = 'S'` (contas com `'N'` compõem despesas operacionais no totalizador `990`).
- **Dimensão gerencial:** quando `PCCENTROCUSTO` não estiver estruturada, `PCCONTA` (`CODCONTA`, `CONTA`) atua como plano de contas gerencial para DRE.

---
*Documentação gerada automaticamente e enriquecida com regras SQL do WinThor.*
