# 📊 Tabela: PCMYFROTA_HISTORICO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| DATAEVENTO | DATE | Data do registro | OPERACIONAL | — |
| MENSAGEM | VARCHAR2(4000) | Mesagem da integração | OPERACIONAL | — |
| STATUS | VARCHAR2(20) | Status do processamento | OPERACIONAL | — |
| EVENTO | VARCHAR2(11) | Qual evento, enviado ou recebido | OPERACIONAL | — |
| IDINTEGRACAOMYFROTA | RAW(16) | Chave de integração do com myfrota | OPERACIONAL | — |
| ENTIDADE | VARCHAR2(20) | Serviço que gerou o registro | OPERACIONAL | — |
| DADOS | CLOB | Sem descrição | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
