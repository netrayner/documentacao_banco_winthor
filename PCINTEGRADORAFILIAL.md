# 📊 Tabela: PCINTEGRADORAFILIAL

### Estrutura de Colunas e Restrições

             Tabela              Coluna  Tipo/Tamanho                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRADORAFILIAL         INTEGRADORA   NUMBER(6,0)                                                             Código da Integradora    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRADORAFILIAL           CODFILIAL   VARCHAR2(2)                                                                  Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRADORAFILIAL IDENTIFICADORFILIAL  VARCHAR2(50)                                           Identificador Filial no Nome do Arquivo            OPERACIONAL                        —
PCINTEGRADORAFILIAL           DIRPEDIDO VARCHAR2(200)                                                 Diretório dos Arquivos de Pedidos            OPERACIONAL                        —
PCINTEGRADORAFILIAL          DIRRETORNO VARCHAR2(200)                               Diretório onde serão gerados os Arquivos de Retorno            OPERACIONAL                        —
PCINTEGRADORAFILIAL       DIRNOTAFISCAL VARCHAR2(200)                         Diretório onde serão gerados os Arquivos de Espelho de NF            OPERACIONAL                        —
PCINTEGRADORAFILIAL           DIRBACKUP VARCHAR2(200)        Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso            OPERACIONAL                        —
PCINTEGRADORAFILIAL             DIRERRO VARCHAR2(200)                      Diretório onde serão gerados os Arquivos de Pedido com erros            OPERACIONAL                        —
PCINTEGRADORAFILIAL                HOST VARCHAR2(250)                                                                          Host FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL            USERNAME  VARCHAR2(20)                                                                       Usuário FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL            PASSWORD  VARCHAR2(20)                                                                         Senha FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL                PORT   NUMBER(4,0)                                                                         Porta FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL       DIRPEDIDO_FTP VARCHAR2(200)                                          Diretório dos Arquivos de Pedidos no FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL      DIRRETORNO_FTP VARCHAR2(200)                        Diretório onde serão gerados os Arquivos de Retorno no FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL   DIRNOTAFISCAL_FTP VARCHAR2(200)                  Diretório onde serão gerados os Arquivos de Espelho de NF no FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL       DIRBACKUP_FTP VARCHAR2(200) Diretório onde serão gerados os Arquivos de Pedidos importados com sucesso no FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL         DIRERRO_FTP VARCHAR2(200)               Diretório onde serão gerados os Arquivos de Pedido com erros no FTP            OPERACIONAL                        —
PCINTEGRADORAFILIAL        DIRDEVOLUCAO VARCHAR2(200)                                    Diretório de Geração dos Arquivos de Devolução            OPERACIONAL                        —
PCINTEGRADORAFILIAL        CODFILIALVAN  VARCHAR2(20)                                                           Código da Filial na VAN            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*