# 📊 Tabela: PCINTEGRACAOPARAMWSH

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela, armazena a numeração sequencial do cadastro | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(200) | Armazena o nome do parâmetro | OPERACIONAL | — |
| VALOR | VARCHAR2(500) | Armazena o valor do parâmetro | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(500) | Armazena a descrição detalhada da funcionalizada do parâmetro | OPERACIONAL | — |
| TIPOVALOR | VARCHAR2(20) | Armazena a tipificação de cada valor do parâmetro. Ex: (string, literal, data, boolean) | OPERACIONAL | — |
| GRUPO | VARCHAR2(40) | Armazena o grupo que cada parâmetro pertence | OPERACIONAL | — |
| ATIVO | VARCHAR2(1) | Armazena o status do parâmetro | OPERACIONAL | — |
| DTCADASTRO | DATE | Armazena a data que o parâmetro foi criado | OPERACIONAL | — |
| DTULTALTER | DATE | Armazena a data de última alteração do parâmetro | OPERACIONAL | — |
| NOMEALIAS | VARCHAR2(200) | Nome alternativo para o parâmetro | OPERACIONAL | — |
| READONLY | VARCHAR2(1) | Definir se o campo será readOnly | OPERACIONAL | — |
| ORDENACAO | NUMBER(10,0) | Definir a ordenação na listagem | OPERACIONAL | — |
| RETORNAVALORDEFAULT | VARCHAR2(1) | Indica se o parâmetro irá retornar o valor default automaticamente depois de um determinado período; | OPERACIONAL | — |
| TEMPORETORNAVALORDEFAULT | NUMBER(5,0) | Indica o tempo em horas para retornar a configuração do valor default do parâmetro; | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
