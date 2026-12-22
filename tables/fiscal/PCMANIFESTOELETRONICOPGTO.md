# 📊 Tabela: PCMANIFESTOELETRONICOPGTO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| NUMTRANSACAO | NUMBER(10,0) | Transação do MDF-e | CHAVE PRIMÁRIA (PK) | — |
| NOMERESPPGTO | VARCHAR2(60) | Nome do responsável do pagamento | OPERACIONAL | — |
| CNPJCPFRESPPGTO | VARCHAR2(20) | CNPJ/CPF do responsável do pagamento | OPERACIONAL | — |
| CODBANCO | VARCHAR2(5) | Código do banco | OPERACIONAL | — |
| CODAGENCIA | VARCHAR2(10) | Código da agência | OPERACIONAL | — |
| CNPJIPEF | VARCHAR2(14) | Número do CNPJ da Instituição de pagamento Eletrônico do Frete | OPERACIONAL | — |
| NUMEVENTO | NUMBER(10,0) | Número sequencial do evento | CHAVE PRIMÁRIA (PK) | — |
| VLCONTRATO | NUMBER(18,6) | Valor total do contrato | OPERACIONAL | — |
| INDPAG | NUMBER(1,0) | Indicador da Forma de Pagamento | OPERACIONAL | — |
| TIPOPAGAMENTO | VARCHAR2(1) | Tipo da forma de pagamento do frete (1=AGENCIA/ CONTA, 2=CNPJIPEF, 3=PIX) | OPERACIONAL | — |
| CHAVEPIX | VARCHAR2(60) | Informar a chave PIX para recebimento do frete | OPERACIONAL | — |
| VLADIANTAMENTO | NUMBER(13,2) | Valor do adiantamento do pagamento. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
