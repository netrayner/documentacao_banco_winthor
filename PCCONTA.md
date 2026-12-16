# 📊 Tabela: PCCONTA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODCONTA | NUMBER(10,0) | Sem descrição | CHAVE PRIMÁRIA (PK) | — |
| CONTA | VARCHAR2(40) | Sem descrição | OPERACIONAL | — |
| GRUPOCONTA | NUMBER(4,0) | Sem descrição | OPERACIONAL | — |
| CODCONTAMASTER | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| TIPO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| INVESTIMENTO | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| BONIFIC | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| VLORCAMES | NUMBER(14,2) | Sem descrição | OPERACIONAL | — |
| FIXAVARIAVEL | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| GERAPROVLANCCONTAB | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| CODCONTACONTRAPARTIDA | NUMBER(10,0) | Sem descrição | OPERACIONAL | — |
| USARATEIOCENTROCUSTO | VARCHAR2(1) | Usa rateio por Centro de Custo? | OPERACIONAL | — |
| CODCENTROCUSTOPADRAO | NUMBER(10,0) | Código do Centro de Custo Padrão | OPERACIONAL | — |
| VERBA | VARCHAR2(1) | Conta contábil de verba. | OPERACIONAL | — |
| CONTACONTABIL | VARCHAR2(12) | Sem descrição | OPERACIONAL | — |
| CODEVENTOINTFOLHA | VARCHAR2(1000) | Cód. Evento folha - RM | OPERACIONAL | — |
| CODSECAOINTFOLHA | VARCHAR2(50) | Código da seção integração folha | OPERACIONAL | — |
| RESTRINGIRNOBALANCETE | VARCHAR2(1) | Campo que define a restricao de apresentacao da conta no balancete (rotina 124) | OPERACIONAL | — |
| UTILIZACENTROCUSTORESTRITO | VARCHAR2(2) | Indica se a conta utiliza restrição de centro de custo | OPERACIONAL | — |
| PRESTACAODECONTAS | VARCHAR2(1) | É conta de prestação de contas? | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
