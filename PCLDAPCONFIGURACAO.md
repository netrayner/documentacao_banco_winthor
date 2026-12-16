# 📊 Tabela: PCLDAPCONFIGURACAO

### Estrutura de Colunas e Restrições

| Coluna | Tipo | Descrição | Restrição | FK |
| --- | --- | --- | --- | --- |
| CODIGO | NUMBER | Identificador único da configuração | CHAVE PRIMÁRIA (PK) | — |
| NOME | VARCHAR2(100) | Nome descritivo da configuração | OPERACIONAL | — |
| LDAPPROTOCOLO | VARCHAR2(10) | Protocolo de acesso | OPERACIONAL | — |
| LDAPENDERECO | VARCHAR2(100) | Endereço do servidor LDAP | OPERACIONAL | — |
| LDAPPORTA | VARCHAR2(10) | Porta de acesso | OPERACIONAL | — |
| SEARCHBASE | VARCHAR2(100) | Texto de consulta no LDAP | OPERACIONAL | — |
| AUTHENTICATIONMETHOD | VARCHAR2(20) | metodo de autenticacao | OPERACIONAL | — |
| USERNAMEDN | VARCHAR2(100) | Nome de usuario | OPERACIONAL | — |
| PASSWORD | VARCHAR2(100) | Senha do usuario | OPERACIONAL | — |
| TIMEOUTWAIT | VARCHAR2(10) | Tempo de espera em milisegundos | OPERACIONAL | — |
| TIMEOUTRETRY | VARCHAR2(10) | Tempo de espera entre nova tentativa | OPERACIONAL | — |
| TIMEOUTATTEMPTS | VARCHAR2(10) | Quantidade de tentativas | OPERACIONAL | — |
| LDAPCLASSUSER | VARCHAR2(100) | Identificação da classe de usuarios | OPERACIONAL | — |
| USERFILTER | VARCHAR2(100) | Filtro de usuarios no LDAP | OPERACIONAL | — |
| USERIDATTRIBUTE | VARCHAR2(100) | Nome do atributo que identifica login | OPERACIONAL | — |
| REALNAMEATTRIBUTE | VARCHAR2(100) | Nome do atributo que identifica o nome | OPERACIONAL | — |
| EMAILATTRIBUTE | VARCHAR2(100) | Nome do atributo que identifica o email | OPERACIONAL | — |
| PASSWORDATTRIBUTE | VARCHAR2(100) | Nome do atributo que identifica a senha | OPERACIONAL | — |
| GROUPTYPE | VARCHAR2(50) | Tipo do grupo de usuarios | OPERACIONAL | — |
| GROUPMEMBERATTRIBUTE | VARCHAR2(100) | Nome do atributo que identifica Grupos | OPERACIONAL | — |
| LDAPGROUPASROLES | VARCHAR2(1) | Importar grupos como perfil S ou N | OPERACIONAL | — |
| USERSUBTREE | VARCHAR2(1) | Usuario sem sub-arvores S ou N | OPERACIONAL | — |
| TYPEDOMAIN | VARCHAR2(1) | Define o tipo de dominio de usuario do LDAP | OPERACIONAL | — |
| USERDOMAIN | VARCHAR2(100) | Descreve o nome do dominio de usuarios | OPERACIONAL | — |

---
*Documentação gerada automaticamente.*
