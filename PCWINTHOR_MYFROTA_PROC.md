# 📊 Tabela: PCWINTHOR_MYFROTA_PROC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAINCLFILA | TIMESTAMP(6) | Data de inclusão do registro. | OPERACIONAL | — |
| CHAVE | RAW(16) | Chave única desta requisição. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(50) | Operação da requisição. | OPERACIONAL | — |
| DADOS | CLOB | Dados da requisição. | OPERACIONAL | — |
| DATAENVIO | TIMESTAMP(6) | Data de envio da requisição. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
