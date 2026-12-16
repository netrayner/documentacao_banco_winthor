# 📊 Tabela: PCREGISTROREQUISICOESSERVICOS

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER(10,0) | Código do registro e pk da tabela | CHAVE PRIMÁRIA (PK) | — |
| DATAHORAREQUISICAO | DATE | Data/ hora que a requisição foi feita | OPERACIONAL | — |
| PROCESSOREQUISITANTE | VARCHAR2(200) | Processo que requisitou o serviço | OPERACIONAL | — |
| SERVICOREQUISITADO | VARCHAR2(200) | Nome/ descrição do serviço que foi requisitado | OPERACIONAL | — |
| RESULTADOREQUISICAO | VARCHAR2(1000) | Texto/ mensagem de resultado da requisição | OPERACIONAL | — |
| CODFILIAL | VARCHAR2(2) | Código da filial onde o serviço foi executado | OPERACIONAL | — |
| IDENTIFICADOR | VARCHAR2(120) | Identificador do registro ou grupo de registro, para facilitar busca dos dados | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
