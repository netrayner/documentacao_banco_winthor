# 📊 Tabela: PCLISTAPRESENTEC

### Estrutura de Colunas e Restrições

          Tabela                 Coluna   Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLISTAPRESENTEC               NUMLISTA    NUMBER(6,0)                                                               Número de Identificação da Lista    CHAVE PRIMÁRIA (PK)                        —
PCLISTAPRESENTEC             DTCADASTRO           DATE                                                                      Data do Cadastro da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC             DTVALIDADE           DATE                                                                      Data de Validade da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC             TIPOEVENTO    VARCHAR2(2)                                                                                 Tipo do Evento            OPERACIONAL                        —
PCLISTAPRESENTEC             DATAEVENTO           DATE                                                                                 Data do evento            OPERACIONAL                        —
PCLISTAPRESENTEC           CIDADEEVENTO  VARCHAR2(100)                                                                               Cidade do Evento            OPERACIONAL                        —
PCLISTAPRESENTEC               UFEVENTO    VARCHAR2(2)                                                                                   UF do evento            OPERACIONAL                        —
PCLISTAPRESENTEC                 CODCLI    NUMBER(6,0)                                                                   Codigo do Cliente Cadastrado            OPERACIONAL                        —
PCLISTAPRESENTEC            NOMETITULAR   VARCHAR2(30)                                                                    Nome do 1º titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC       SOBRENOMETITULAR   VARCHAR2(50)                                                                  Sobrenome do titular da lista            OPERACIONAL                        —
PCLISTAPRESENTEC           EMAILTITULAR  VARCHAR2(200)                                                                      Email do titular da lista            OPERACIONAL                        —
PCLISTAPRESENTEC             CPFTITULAR   VARCHAR2(11)                                                                        CPF do titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC        ENDERECOTITULAR  VARCHAR2(100)                                                                   Endereço do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          NUMEROTITULAR   VARCHAR2(20)                                                         Número do Endereço do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          COMPLETITULAR   VARCHAR2(50)                                                    Complemento do Endereço do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          CIDADETITULAR  VARCHAR2(100)                                                                     Cidade do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC              UFTITULAR    VARCHAR2(2)                                                                         UF do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC        TELEFONETITULAR   VARCHAR2(20)                                                                   Telefone do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC         CELULARTITULAR   VARCHAR2(20)                                                                    Celular do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC             CEPTITULAR    VARCHAR2(9)                                                                        CEP do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC             NOMECOMPLE   VARCHAR2(30)                                                                    Nome do 2º Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC        SOBRENOMECOMPLE   VARCHAR2(50)                                                               Sobrenome do 2º Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC            EMAILCOMPLE  VARCHAR2(200)                                                                   EMAIL do 2º Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC         NOMEPAITITULAR  VARCHAR2(100)                                                                Nome do Pai do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC         NOMEMAETITULAR  VARCHAR2(100)                                                                Nome da Mãe do Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          NOMEPAICOMPLE  VARCHAR2(100)                                                             Nome do Pai do 2º Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          NOMEMAECOMPLE  VARCHAR2(100)                                                             Nome da Mãe do 2º Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC                 STATUS    VARCHAR2(1)                                                           Situação da Lista (Ativa ou Inativa)            OPERACIONAL                        —
PCLISTAPRESENTEC        CODFUNCCADASTRO    NUMBER(6,0)                                                    Codigo do Funcionário que Cadastrou a Lista            OPERACIONAL                        —
PCLISTAPRESENTEC           DTINATIVACAO           DATE                                                                    Data de Inativação da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC       MOTIVOINATIVACAO VARCHAR2(4000)                                                                  Motivo da Inativação da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC      CODFUNCINATIVACAO    NUMBER(6,0)                                                     Codigo do Funcionário que Inativou a Lista            OPERACIONAL                        —
PCLISTAPRESENTEC               MENSAGEM           CLOB                                                               Mensagem para o Titular da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC          BAIRROTITULAR   VARCHAR2(50)                                                                              Bairro do Titular            OPERACIONAL                        —
PCLISTAPRESENTEC             CODCREDITO    NUMBER(6,0)                                                           Codigo do Crédito Gerado na PCCRECLI            OPERACIONAL                        —
PCLISTAPRESENTEC           DTFECHAMENTO           DATE                                                                  Data do Encerramento da Lista            OPERACIONAL                        —
PCLISTAPRESENTEC            LOCALEVENTO   VARCHAR2(40)                                                                                Local do evento            OPERACIONAL                        —
PCLISTAPRESENTEC ACEITAQTACIMAINFORMADA    VARCHAR2(1) Permite que seja vendido quandidade dos itens acima da quantidade informada pelo dono da lista            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*