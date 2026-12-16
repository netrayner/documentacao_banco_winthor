# 📊 Tabela: PCINTEGRACAODADOSEMPRESA

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| ID | NUMBER(10,0) | Chave primária da tabela | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(40) | Nome da empresa API | OPERACIONAL | — |
| URLBASE | VARCHAR2(80) | Url base da empresa API | OPERACIONAL | — |
| TOKENCLIENTE | CLOB | Armazena o token da empresa API | OPERACIONAL | — |
| WTA | VARCHAR2(1) | Registra se a empresa API pertence ao WTA | OPERACIONAL | — |
| DTSOLICITACAOTOKEN | DATE | Data da solicitação do token | OPERACIONAL | — |
| TOKENTEMPOEXPIRACAO | NUMBER(10,0) | Armazena o tempo de expiração do token | OPERACIONAL | — |
| VERSAO | VARCHAR2(20) | Armazena a versão do layout instalado | OPERACIONAL | — |
| PROJETONOME | VARCHAR2(40) | Armazena o nome do layout instalado | OPERACIONAL | — |
| CONFIGURACAOERP | CLOB | Sem descrição | OPERACIONAL | — |
| MULTIFILIAL | VARCHAR2(1) | Informa se a empresa irá trabalhar com o processo de multiplas filiais. | OPERACIONAL | — |
| REFRESHTOKEN | CLOB | Refresh token da empresa API. | OPERACIONAL | — |
| DESCRICAO | VARCHAR2(4000) | Descricao da Integracao | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
