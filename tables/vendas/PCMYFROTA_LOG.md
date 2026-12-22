# 📊 Tabela: PCMYFROTA_LOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAEVENTO | TIMESTAMP(6) | Data do evento. | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(4000) | Mensagem de log. | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status do log. | OPERACIONAL | — |
| DADOS | CLOB | Valores alterados. | OPERACIONAL | — |
| EVENTO | VARCHAR2(11) | Evento realizado. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
