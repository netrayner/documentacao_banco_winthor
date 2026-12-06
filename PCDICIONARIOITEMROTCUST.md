# 📊 Tabela: PCDICIONARIOITEMROTCUST

### Estrutura de Colunas e Restrições

                 Tabela               Coluna  Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDICIONARIOITEMROTCUST            CODROTINA   NUMBER(4,0)                                                Nome do campo    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOITEMROTCUST            NOMECAMPO VARCHAR2(100)                                               Nome da tabela    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOITEMROTCUST           NOMEOBJETO VARCHAR2(100)                                               Campo editável    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOITEMROTCUST             EDITAVEL       CHAR(1)                                            Campo obrigatório            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST          OBRIGATORIO       CHAR(1)                                             Máscara do campo            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST              MASCARA  VARCHAR2(30)                                        Ordenação no cadastro            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST             ORDEMCAD        NUMBER                                        Ordenação na pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST             ORDEMPSQ        NUMBER                                          Visível na pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST       USARNAPESQUISA       CHAR(1)                             Visível no resultado da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST        EXIBIRRESPESQ       CHAR(1)         Pesquisa: Campo complementar a pesquisa de registros            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST          PSQAUXILIAR VARCHAR2(100)       Pesquisa: Campos que serão exibido no grid da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST             PSQCAMPO VARCHAR2(200)                            Pesquisa: Filtro fixo da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST            PSQFILTRO VARCHAR2(200)      Pesquisa: Descrição de retorno do resultado da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST  PSQRETORNODESCRICAO VARCHAR2(200)                            Pesquisa: Tabela base da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST            PSQOBJETO VARCHAR2(100)                                 Seção ou agrupador de campos            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST                SECAO VARCHAR2(200)                                    Valor default do registro            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST         VALORDEFAULT  VARCHAR2(30)                                          Vísivel no cadastro            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST              VISIVEL       CHAR(1)                  Código da rotina que da manutenção no campo            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST         CODROTINACAD   NUMBER(4,0)                      Se o campo gera ou não log de alteração            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST              GERALOG       CHAR(1) Formatação do campo: U: Caixa alta, N: Livre, L: Caixa baixa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST             CHARCASE       CHAR(1)         Pesquisa: Código de retorno do resultado da pesquisa            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST     PSQRETORNOCODIGO VARCHAR2(200)                                               Ajuda do campo            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST                AJUDA VARCHAR2(255)                                                          Sem descrição            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST          EXECUTAACAO   NUMBER(2,0)             Executação a ação parametrizada para este campo.            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST           DTCADASTRO          DATE                                             Data de Cadastro            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST CODCONTROLE_EDITAVEL   NUMBER(6,0)                                                          Sem descrição            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST  PSQRETIRACARACTERES       CHAR(1)                                                          Sem descrição            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST            AUTOGERAR VARCHAR2(150)                                   Descricao coluna AUTOGERAR            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST         CRIPTOGRAFAR   VARCHAR2(1)                            Criptografar informação no banco.            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST         PSQFILTRO131 VARCHAR2(500)                CONTEM SCRIPT DE ACESSO A DADOS DA ROTINA 133            OPERACIONAL                        —
PCDICIONARIOITEMROTCUST            CODROTULO  VARCHAR2(40)                                             Código do Rótulo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*