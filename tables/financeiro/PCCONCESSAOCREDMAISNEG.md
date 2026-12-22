# 📊 Tabela: PCCONCESSAOCREDMAISNEG

> **Descrição (Oracle):** Solicitações de concessão de credito mais negócios

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| PROTOCOLNUMBER | VARCHAR2(50) | Número do Protocolo | OPERACIONAL | — |
| DATASOLICITACAO | TIMESTAMP(6) | Data da Solicitação | OPERACIONAL | — |
| LIMITECREDDESEJADO | NUMBER(12,2) | Limite de Crédito Desejado | OPERACIONAL | — |
| CODCLI | NUMBER(9,0) | Código de Cliente | OPERACIONAL | — |
| LIMITECREDAPROVADO | NUMBER(12,2) | Limite de Crédito Aprovado | OPERACIONAL | — |
| DATAHORAAVALIACAO | TIMESTAMP(6) | Data e Hora da Avaliação | OPERACIONAL | — |
| STATUS | VARCHAR2(2) | Status da concessão de crédito | OPERACIONAL | — |
| ID | NUMBER(10,0) | Identificação da Concessão de Crédito | CHAVE PRIMÁRIA (PK) | — |
| ERPID | VARCHAR2(50) | Identificação do Cliente | OPERACIONAL | — |
| OBS | VARCHAR2(100) | Observação | OPERACIONAL | — |
| DATAHORACONFIRMACAO | TIMESTAMP(6) | Data e Hora da Confirmação | OPERACIONAL | — |
| REQUISICAO | CLOB | Requisição de Limite | OPERACIONAL | — |
| RETORNO | CLOB | Retorno da Solicitação | OPERACIONAL | — |
| RETORNO_CONCESSAO | CLOB | Retorno da Concessão | OPERACIONAL | — |
| STATUSPROCESS | VARCHAR2(1) | Status do processamento de solicitação de concessão | OPERACIONAL | — |
| DTEXECUCAO | TIMESTAMP(6) | Data da execução | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
