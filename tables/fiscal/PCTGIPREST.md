# 📊 Tabela: PCTGIPREST

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| STATUS | VARCHAR2(100) | Status do título com a integração TGI | OPERACIONAL | — |
| DTENVIO | DATE | Data de envio do título para integração TGI | OPERACIONAL | — |
| DTRETORNO | DATE | Data de retorno do título da integração TGI | OPERACIONAL | — |
| SOLICITACAO | NUMBER(10,0) | Número da solicitação | OPERACIONAL | — |
| NUMTRANSVENDA | NUMBER(10,0) | Número da transação de vendas | OPERACIONAL | — |
| PREST | VARCHAR2(2) | Prestação do título | OPERACIONAL | — |
| PROTOCOLOPOSTAGEM | VARCHAR2(100) | Protocolo de postagem do Tgi | OPERACIONAL | — |
| DATAPROTOCOLO | DATE | Data do protocolo do Tgi | OPERACIONAL | — |
| CUSTAS | NUMBER(18,6) | Valor da despesa do Tgi | OPERACIONAL | — |
| PROTOCOLOQWA | VARCHAR2(100) | Protocolo do sistema do Tgi | OPERACIONAL | — |
| CODTITULOQWA | VARCHAR2(20) | Chave única para o sistema do Tgi | OPERACIONAL | — |
| CODOCORRENCIA | VARCHAR2(5) | Código da ocorrência informado pelo Tgi | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
