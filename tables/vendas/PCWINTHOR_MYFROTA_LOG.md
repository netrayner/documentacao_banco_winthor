# 📊 Tabela: PCWINTHOR_MYFROTA_LOG

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAEVENTO | TIMESTAMP(6) | A data que ocorreu o evento. | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(512) | A mensagem do motivo do log. | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status do registro gravado, podendo ser "EmProcessamento", "Processado", "Erro" ou "Conflito". | OPERACIONAL | — |
| DADOS | XMLTYPE | Os dados da requisição. | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
