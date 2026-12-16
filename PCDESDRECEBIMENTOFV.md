# 📊 Tabela: PCDESDRECEBIMENTOFV

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSVENDA_PCPREST | NUMBER(10,0) | Número transação de venda do título no contas a receber | OPERACIONAL | — |
| PREST_PCPREST | VARCHAR2(2) | Prestação do título no contas a receber | OPERACIONAL | — |
| NUMTRANSVENDA_PCRECEBIMENTOFV | NUMBER(10,0) | Número transação de venda no recebimento do força de vendas | OPERACIONAL | — |
| PREST_PCRECEBIMENTOFV | VARCHAR2(2) | Prestação do título no recebimento do força de vendas | OPERACIONAL | — |
| DESDOBRAMENTOEFETUADO | VARCHAR2(1) | INDICA SE O DESDOBRAMENTO FOI APLICADO NA PCPREST (S = SIM, N=NAO) | OPERACIONAL | — |
| SEQUENCIAL_DESDOBRAMENTO | NUMBER(8,0) | CODIGO DE IDENTICAÇÃO (SEQUENCIAL) DA OPERAÇÃO, SE FOI ENVOLVIDO VARIOS TITULOS, TODOS ELES DEVEM TER O MESMO IDENTIFICADOR. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
