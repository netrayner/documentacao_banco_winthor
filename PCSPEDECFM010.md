# 📊 Tabela: PCSPEDECFM010

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(8,0) | Identificador único do registro (PK) | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | Cód da filial  do lançamento | OPERACIONAL | — |
| EXERCICIO | NUMBER(4,0) | Ano do lançamento | OPERACIONAL | — |
| CODCONTA | VARCHAR2(30) | Código da conta do plano de contas | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(400) | Descrição do lançamento | OPERACIONAL | — |
| DTCRIACAO | DATE | Data de criação do registro | OPERACIONAL | — |
| CODCONTAPLANOA | VARCHAR2(7) | Código do lançamento de origem da conta | OPERACIONAL | — |
| DTLIMITEUSODALDO | DATE | Data limite para uso do saldo da conta | OPERACIONAL | — |
| TIPOTRIBUTO | CHAR(1) | I=Imposto de Renda Pessoa Jurídica | OPERACIONAL | — |
| SALDOINICIAL | NUMBER(22,4) | Saldo inicial | OPERACIONAL | — |
| SINAL | CHAR(1) | D = débito ou C = Crédito | OPERACIONAL | — |
| CNPJ | VARCHAR2(18) | CNPJ da empresa credora | OPERACIONAL | — |
| LALUR | CHAR(1) | S = LALUR ou N = LACS | OPERACIONAL | — |
| CODCONTAPLANOB | VARCHAR2(10) | Código do plano de conta ECF tipo B | OPERACIONAL | — |
| DTLIMITEUSODALDOB | DATE | Data limite de uso da conta do plano de conta B | OPERACIONAL | — |
| TIPOTRIBUTOB | VARCHAR2(1) | Tipo de tributo da conta do plano de conta B | OPERACIONAL | — |
| DESCRICAO_CONTA_PLANOB | VARCHAR2(500) | Descrição da conta do plano de conta B do ECF | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
