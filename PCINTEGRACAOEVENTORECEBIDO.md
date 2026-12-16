# 📊 Tabela: PCINTEGRACAOEVENTORECEBIDO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ORIGEM | VARCHAR2(50) | Origem do evento. | OPERACIONAL | — |
| CODIGOORIGEM | VARCHAR2(100) | Código de identificação da origem. | OPERACIONAL | — |
| OBSERVACAO | CLOB | Observação referente ao evento. | OPERACIONAL | — |
| TOKEN | CLOB | Token que identifica a requisição. | OPERACIONAL | — |
| DTCADASTRO | DATE | Data de cadastro do evento. | OPERACIONAL | — |
| DTULTALTER | DATE | Data de alteração do evento. | OPERACIONAL | — |
| CODIGOPROCESSO | NUMBER(10,0) | Códgo de identificação do processo. | OPERACIONAL | — |
| DESCRICAOPROCESSO | VARCHAR2(200) | Descrição do processo. | OPERACIONAL | — |
| PROCESSADO | VARCHAR2(1) | Identifica se o registro já foi processado por alguma aplicação; | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
