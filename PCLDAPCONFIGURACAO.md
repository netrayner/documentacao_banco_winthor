# 📊 Tabela: PCLDAPCONFIGURACAO

### Estrutura de Colunas e Restrições

            Tabela               Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLDAPCONFIGURACAO               CODIGO        NUMBER         Identificador único da configuração    CHAVE PRIMÁRIA (PK)                        —
PCLDAPCONFIGURACAO                 NOME VARCHAR2(100)             Nome descritivo da configuração            OPERACIONAL                        —
PCLDAPCONFIGURACAO        LDAPPROTOCOLO  VARCHAR2(10)                         Protocolo de acesso            OPERACIONAL                        —
PCLDAPCONFIGURACAO         LDAPENDERECO VARCHAR2(100)                   Endereço do servidor LDAP            OPERACIONAL                        —
PCLDAPCONFIGURACAO            LDAPPORTA  VARCHAR2(10)                             Porta de acesso            OPERACIONAL                        —
PCLDAPCONFIGURACAO           SEARCHBASE VARCHAR2(100)                   Texto de consulta no LDAP            OPERACIONAL                        —
PCLDAPCONFIGURACAO AUTHENTICATIONMETHOD  VARCHAR2(20)                      metodo de autenticacao            OPERACIONAL                        —
PCLDAPCONFIGURACAO           USERNAMEDN VARCHAR2(100)                             Nome de usuario            OPERACIONAL                        —
PCLDAPCONFIGURACAO             PASSWORD VARCHAR2(100)                            Senha do usuario            OPERACIONAL                        —
PCLDAPCONFIGURACAO          TIMEOUTWAIT  VARCHAR2(10)             Tempo de espera em milisegundos            OPERACIONAL                        —
PCLDAPCONFIGURACAO         TIMEOUTRETRY  VARCHAR2(10)        Tempo de espera entre nova tentativa            OPERACIONAL                        —
PCLDAPCONFIGURACAO      TIMEOUTATTEMPTS  VARCHAR2(10)                    Quantidade de tentativas            OPERACIONAL                        —
PCLDAPCONFIGURACAO        LDAPCLASSUSER VARCHAR2(100)         Identificação da classe de usuarios            OPERACIONAL                        —
PCLDAPCONFIGURACAO           USERFILTER VARCHAR2(100)                  Filtro de usuarios no LDAP            OPERACIONAL                        —
PCLDAPCONFIGURACAO      USERIDATTRIBUTE VARCHAR2(100)       Nome do atributo que identifica login            OPERACIONAL                        —
PCLDAPCONFIGURACAO    REALNAMEATTRIBUTE VARCHAR2(100)      Nome do atributo que identifica o nome            OPERACIONAL                        —
PCLDAPCONFIGURACAO       EMAILATTRIBUTE VARCHAR2(100)     Nome do atributo que identifica o email            OPERACIONAL                        —
PCLDAPCONFIGURACAO    PASSWORDATTRIBUTE VARCHAR2(100)     Nome do atributo que identifica a senha            OPERACIONAL                        —
PCLDAPCONFIGURACAO            GROUPTYPE  VARCHAR2(50)                   Tipo do grupo de usuarios            OPERACIONAL                        —
PCLDAPCONFIGURACAO GROUPMEMBERATTRIBUTE VARCHAR2(100)      Nome do atributo que identifica Grupos            OPERACIONAL                        —
PCLDAPCONFIGURACAO     LDAPGROUPASROLES   VARCHAR2(1)          Importar grupos como perfil S ou N            OPERACIONAL                        —
PCLDAPCONFIGURACAO          USERSUBTREE   VARCHAR2(1)              Usuario sem sub-arvores S ou N            OPERACIONAL                        —
PCLDAPCONFIGURACAO           TYPEDOMAIN   VARCHAR2(1) Define o tipo de dominio de usuario do LDAP            OPERACIONAL                        —
PCLDAPCONFIGURACAO           USERDOMAIN VARCHAR2(100)      Descreve o nome do dominio de usuarios            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*