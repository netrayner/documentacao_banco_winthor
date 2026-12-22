# 📊 Tabela: PCMYFROTA_PROC

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAINCLFILA | TIMESTAMP(6) | Data de inclusão na fila. | OPERACIONAL | — |
| CHAVE | RAW(16) | Chave de identificação. | OPERACIONAL | — |
| OPERACAO | VARCHAR2(50) | Operação realizada. | OPERACIONAL | — |
| DADOS | CLOB | Valores alterados. | OPERACIONAL | — |
| DATAENVIO | TIMESTAMP(6) | Data de envio dos valores. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
