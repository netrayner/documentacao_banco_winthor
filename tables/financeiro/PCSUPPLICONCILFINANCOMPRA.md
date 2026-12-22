# 📊 Tabela: PCSUPPLICONCILFINANCOMPRA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| BORDERO | VARCHAR2(6) | Número do bôrdero | OPERACIONAL | — |
| CNPJ | VARCHAR2(14) | CNPJ do cliente | OPERACIONAL | — |
| CODIGOCLIENTE | NUMBER(8,0) | Código do cliente | CHAVE ESTRANGEIRA (FK) | [PCSUPPLICLIENTE](../vendas/PCSUPPLICLIENTE.md) |
| CONFIRMACAOPAGAMENTO | NUMBER(1,0) | Indica se o lançamento está agendado (0) ou se será pago no dia (1) | OPERACIONAL | — |
| DATAPAGAMENTO | DATE | Data do pagamento da nota | OPERACIONAL | — |
| DATAVENCIMENTOPARCELA | DATE | Data do vencimento da parcela da nota | OPERACIONAL | — |
| ID | NUMBER(8,0) | Chave da tabela | CHAVE PRIMÁRIA (PK) | — |
| NUMEROCARTAO | VARCHAR2(16) | Número do cartão do cliente | OPERACIONAL | — |
| NUMEROPARCELA | NUMBER(2,0) | Número da Parcela. Caso seja efetuado o pagamento de todo o contrato, o campo será preechido com zero. | OPERACIONAL | — |
| NUMEROTRANSACAO | VARCHAR2(14) | Número da Nota Fiscal | OPERACIONAL | — |
| PAGAMENTOANTECIPADO | NUMBER(1,0) | Pagamento antecipado? | OPERACIONAL | — |
| QTDTOTALPARCELAS | NUMBER(2,0) | Quantidade de Parcelas do Contrato | OPERACIONAL | — |
| VALORCOMPRA | NUMBER(16,4) | Valor da compra | OPERACIONAL | — |
| VALORDESCONTO | NUMBER(16,4) | Valor do desconto | OPERACIONAL | — |
| VALORIMPOSTOS | NUMBER(16,4) | Valor dos impostos | OPERACIONAL | — |
| VALORLANCAMENTO | NUMBER(16,4) | Valor do lançamento da nota | OPERACIONAL | — |
| VALORPARCELA | NUMBER(16,4) | Valor da parcela da nota | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
