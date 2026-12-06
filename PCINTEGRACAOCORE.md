# 📊 Tabela: PCINTEGRACAOCORE

### Estrutura de Colunas e Restrições

          Tabela             Coluna  Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOCORE                 ID  NUMBER(20,0)                                                                       Chave primária da tabela    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOCORE          IDWINTHOR  NUMBER(10,0) Id referente ao tipo de integraçao realizado com o winthor. Ex: numtransvenda, codprod, codcli            OPERACIONAL                        —
PCINTEGRACAOCORE        DATACRIACAO          DATE                                                                      Data de criação da tabela            OPERACIONAL                        —
PCINTEGRACAOCORE      IDROTASERVICO  NUMBER(10,0)                                  Chave estrangeira que faz referência a tabela de rota serviço            OPERACIONAL                        —
PCINTEGRACAOCORE     DADOSRECEBIDOS          CLOB                                                      Armazena os dados recebidos da requisição            OPERACIONAL                        —
PCINTEGRACAOCORE DADOSTRANSFORMADOS          CLOB                                                                Armazena os dados transformados            OPERACIONAL                        —
PCINTEGRACAOCORE   DADOSDEPENDENTES          CLOB                                                                  Armazena os dados dependentes            OPERACIONAL                        —
PCINTEGRACAOCORE          IDEXTERNO VARCHAR2(100)                                                         Armazena os id externo das integrações            OPERACIONAL                        —
PCINTEGRACAOCORE         TENTATIVAS   NUMBER(5,0)                                                           Quantidade de tentativas de execução            OPERACIONAL                        —
PCINTEGRACAOCORE      TIPODOCUMENTO  VARCHAR2(40)                                                                   Tipo documento da integração            OPERACIONAL                        —
PCINTEGRACAOCORE         OBSERVACAO          CLOB                          Armazena os dados de observação tanto para sucesso, quanto para falha            OPERACIONAL                        —
PCINTEGRACAOCORE       IDREQUISICAO VARCHAR2(100)                                                                Id requisição referente ao lote            OPERACIONAL                        —
PCINTEGRACAOCORE    DATASINCRONISMO          DATE                                                               Armazenada a data de sincronismo            OPERACIONAL                        —
PCINTEGRACAOCORE  IDPROCESSOWINTHOR   NUMBER(1,1)                                                              Armazena o id do processo winthor            OPERACIONAL                        —
PCINTEGRACAOCORE    IDDADOSRECEBIDO  NUMBER(20,0)                               Chave extrangeira que faz referência a tabela de dados recebidos CHAVE ESTRANGEIRA (FK) PCINTEGRACAODADOSRECEBIDOS
PCINTEGRACAOCORE             STATUS   VARCHAR2(2)                       Armazena o status da integração. Ex: 1 - recebido, 2- sucesso e 3 - erro            OPERACIONAL                        —
PCINTEGRACAOCORE          IDINTERNO VARCHAR2(100)                                                               Armazena o id interno do winthor            OPERACIONAL                        —
PCINTEGRACAOCORE         DTULTALTER          DATE                                                            Armazena a data de última alteração            OPERACIONAL                        —
PCINTEGRACAOCORE PAYLOADCONFIRMACAO          CLOB                                                              Armazena o payload de confirmação            OPERACIONAL                        —
PCINTEGRACAOCORE  IDREQUISICAOENVIO VARCHAR2(100)                                     Armazena o ID de requisição para envio (referente ao lote)            OPERACIONAL                        —
PCINTEGRACAOCORE IDROTASERVICOENVIO  NUMBER(10,0)                                                                     Id rota serviço para envio            OPERACIONAL                        —
PCINTEGRACAOCORE          VARIAVEIS          CLOB               Coluna destinada ao armazenamento das variáveis utilizadas na execução do fluxo;            OPERACIONAL                        —
PCINTEGRACAOCORE        REPROCESSAR   VARCHAR2(1)                                           Indica se o registro está sendo reprocessado ou não;            OPERACIONAL                        —
PCINTEGRACAOCORE            IDFLUXO  NUMBER(10,0)                                                                Coluna para referenciar o fluxo            OPERACIONAL                        —
PCINTEGRACAOCORE   CODEMPRESAFILIAL VARCHAR2(255)                                                          Código da empresa filial do registro.            OPERACIONAL                        —
PCINTEGRACAOCORE     IDCARGAINICIAL  NUMBER(10,0)                                                                            Id da carga inicial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*