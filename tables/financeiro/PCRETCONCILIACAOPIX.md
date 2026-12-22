# 📊 Tabela: PCRETCONCILIACAOPIX

> **Descrição (Oracle):** Tabela utilizada para armazenar as informações do retorno da conciliação do PIX da API

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CONCILIACAOID | NUMBER(14,0) | Identificador da Conciliacao | CHAVE PRIMÁRIA (PK) | — |
| CODFILIAL | VARCHAR2(2) | O Código da Filial a qual a conciliação pertence | OPERACIONAL | — |
| NSUPAGDIGITAL | VARCHAR2(50) | Número identificador da transação PCPREST | OPERACIONAL | — |
| CLIENTEID | VARCHAR2(20) | Identificador do Cliente Retorno TPI | OPERACIONAL | — |
| CNPJCLIENTE | VARCHAR2(20) | CNPJ da Empresa | OPERACIONAL | — |
| TIPOPAGAMENTO | VARCHAR2(20) | Tipo do método do Pagamento = PIX , ou EWallet | OPERACIONAL | — |
| DTCRIACAO | TIMESTAMP(6) | Data da Criação | OPERACIONAL | — |
| DTHORAPROCESSAMENTO | TIMESTAMP(6) | Data Hora do retorno da Requisição TPI | OPERACIONAL | — |
| VLTRANSACAO | NUMBER(10,2) | Valor Bruto da Transação | OPERACIONAL | — |
| VLDEPOSITADO | NUMBER(10,2) | Valor Liquido com desconto das taxas | OPERACIONAL | — |
| VLTAXA | NUMBER(10,2) | Valor da Taxa / Deduções | OPERACIONAL | — |
| TRANSACAOPAGID | VARCHAR2(50) | Identificador da Transação do pagamento | OPERACIONAL | — |
| PROCESSADORAID | VARCHAR2(50) | Identificador da Operadora | OPERACIONAL | — |
| TRANSACAOEXID | VARCHAR2(50) | Identificador da Transação Externa | OPERACIONAL | — |
| MOTIVO | VARCHAR2(200) | Descrição do motivo da Conciliação | OPERACIONAL | — |
| STATUS | VARCHAR2(1) | Informa se o titulo da conciliação consta baixado ou não (S ou N) | OPERACIONAL | — |
| ARQUIVORETORNO | CLOB | Arquivo JSON retorno | OPERACIONAL | — |
| TENTATIVASPROCESSAMENTO | NUMBER(2,0) | Quantidade de tentativas para processar a conciliação do titulo | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
