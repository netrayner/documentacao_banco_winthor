# 📊 Tabela: PCBRINDEEX

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODBREX | NUMBER(6,0) | Código da campanha de brinde | CHAVE PRIMÁRIA (PK) | — |
| DESCRICAO | VARCHAR2(200) | \tTítulo da campanha.\t | OPERACIONAL | — |
| DTINICIO | DATE | \tInício de vigência da campanha. Data e Hora.\t | OPERACIONAL | — |
| DTFIM | DATE | \tFim de vigência da campanha. Data e Hora.\t | OPERACIONAL | — |
| DTCANCEL | DATE | \tData do cancelamento do brinde.\t | OPERACIONAL | — |
| VENDAFV | VARCHAR2(1) | \tDefine se a campanha deverá ser validada no Força de Vendas.\t | OPERACIONAL | — |
| USAAS | VARCHAR2(1) | \tS/"N", determina se a campanha estará disponível para o Auto-Serviço.\t | OPERACIONAL | — |
| MOVCCRCA | VARCHAR2(1) | \tS/"N", determina se o valor de brinde gerado pela campanha será debitado do C/C Flex do RCA.\t | OPERACIONAL | — |
| QTMAXBRINDES | NUMBER(18,6) | \tDetermina uma qtde máxima de brindes a serem contemplados pela campanha("Estoque" de brindes).\t | OPERACIONAL | — |
| VENDABALCAO | VARCHAR2(1) | \tDefine se a campanha deverá ser validada na venda Balcão.\t | OPERACIONAL | — |
| VENDABALCAORESERVA | VARCHAR2(1) | \tDefine se a campanha deverá ser validada na venda Balcão Reserva.\t | OPERACIONAL | — |
| VENDATELEMARK | VARCHAR2(1) | \tDefine se a campanha deverá ser validada no Telemarketing.\t | OPERACIONAL | — |
| VENDACALLCENTER | VARCHAR2(1) | \tDefine se a campanha deverá ser validada no Call Center.\t | OPERACIONAL | — |
| DTINCLUSAO | DATE | \tData da inclusão do brinde no banco de dados.\t | OPERACIONAL | — |
| ACUMULATIVA | VARCHAR2(1) | Acumulativa | OPERACIONAL | — |
| USAALIENACAO | VARCHAR2(1) | Usa processo de alienação | OPERACIONAL | — |
| ABATERDEV | VARCHAR2(1) | Valida se deve abater as devoluções. | OPERACIONAL | — |
| QTMAXBRINDESCLI | NUMBER(18,6) | Qtde máx. de brindes para cliente por item. | OPERACIONAL | — |
| QTACUMULADAVENDA | NUMBER(18,6) | Quantidade de multiplos a ser acumulada | OPERACIONAL | — |
| DESCONSIDERARIMPOSTOS | VARCHAR2(1) | Desconsiderar impostos | OPERACIONAL | — |
| QTBRINDESDISP | NUMBER(18,6) | Quantidade de brinde disponivel | OPERACIONAL | — |
| SISTEMATICA | VARCHAR2(4000) | Sistematica da política de brinde | OPERACIONAL | — |
| APENASVALIDATV5 | VARCHAR2(1) | Deffini se campanha apenas valida TV5 | OPERACIONAL | — |
| TIPOCONTACORRENTE | VARCHAR2(1) | Tipo de conta corrente movimentada: RCA, Supervisor ou Gerente | OPERACIONAL | — |
| PERCFORNEC | NUMBER(10,4) | Percentual custeado pelo fornecedor | OPERACIONAL | — |
| NUMVERBA | NUMBER(8,0) | Nr. da verba atribuída a campanha. | OPERACIONAL | — |
| PERCCUSTFORNEC | NUMBER(12,4) | Percentual custeado pelo fornecedor. | OPERACIONAL | — |
| VENDAECOMMERCE | VARCHAR2(1) | Indica se a campanha estará disponível para o tipo de venda "e-Commerce" | OPERACIONAL | — |
| SYNCFV | VARCHAR2(1) | Sem descrição | OPERACIONAL | — |
| DTMXSALTER | DATE | Sem descrição | OPERACIONAL | — |
| OBSERVACAO | VARCHAR2(100) | Observações na política de brinde. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
