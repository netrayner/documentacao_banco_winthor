# 📊 Tabela: PCINTEGRACAODADOSEMPRESA

### Estrutura de Colunas e Restrições

                  Tabela              Coluna   Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAODADOSEMPRESA                  ID   NUMBER(10,0)                                                Chave primária da tabela    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAODADOSEMPRESA                NOME   VARCHAR2(40)                                                     Nome da empresa API            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA             URLBASE   VARCHAR2(80)                                                 Url base da empresa API            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA        TOKENCLIENTE           CLOB                                         Armazena o token da empresa API            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA                 WTA    VARCHAR2(1)                               Registra se a empresa API pertence ao WTA            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA  DTSOLICITACAOTOKEN           DATE                                            Data da solicitação do token            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA TOKENTEMPOEXPIRACAO   NUMBER(10,0)                                  Armazena o tempo de expiração do token            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA              VERSAO   VARCHAR2(20)                                   Armazena a versão do layout instalado            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA         PROJETONOME   VARCHAR2(40)                                     Armazena o nome do layout instalado            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA     CONFIGURACAOERP           CLOB                                                                     Sem descrição            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA         MULTIFILIAL    VARCHAR2(1) Informa se a empresa irá trabalhar com o processo de multiplas filiais.            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA        REFRESHTOKEN           CLOB                                           Refresh token da empresa API.            OPERACIONAL                        —
PCINTEGRACAODADOSEMPRESA           DESCRICAO VARCHAR2(4000)                                                 Descricao da Integracao            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*