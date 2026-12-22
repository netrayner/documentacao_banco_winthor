# 📊 Tabela: PCSUPPLICONCILFINANPAGAMENTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| AGENCIA | VARCHAR2(9) | Número da agência para onde foi enviado o pagamento | OPERACIONAL | — |
| BANCO | VARCHAR2(3) | Número do banco para onde foi enviado o pagamento | OPERACIONAL | — |
| BORDERO | VARCHAR2(50) | Número do bôrdero | OPERACIONAL | — |
| CODIGOEMPRESA | VARCHAR2(2) | Código da empresa do cliente | OPERACIONAL | — |
| CODIGOLOJA | VARCHAR2(4) | Código da loja do cliente | OPERACIONAL | — |
| CONTA | VARCHAR2(20) | Número da conta para onde foi enviado o pagamento | OPERACIONAL | — |
| DATAPAGAMENTO | DATE | Data de envio do pagamento | OPERACIONAL | — |
| EVENTO | VARCHAR2(7) | Tipo de evento | OPERACIONAL | — |
| HISTORICO | VARCHAR2(100) | Histórico informado referente ao lançamento | OPERACIONAL | — |
| ID | NUMBER(8,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOMECREDITO | VARCHAR2(60) | Razão social do cliente | OPERACIONAL | — |
| SINAL | NUMBER(2,0) | Sinal que indica se o lançamento é a Débito (-) ou Crédito(+) | OPERACIONAL | — |
| VALORLANCAMENTO | NUMBER(16,4) | Valor do pagamento | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
