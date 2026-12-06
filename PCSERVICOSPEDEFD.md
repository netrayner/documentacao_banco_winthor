# 📊 Tabela: PCSERVICOSPEDEFD

### Estrutura de Colunas e Restrições

          Tabela                        Coluna Tipo/Tamanho                                                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSERVICOSPEDEFD                    CODSERVICO  NUMBER(8,0)                                Código do serviço que faz vinculo com a PCLANC            OPERACIONAL                        —
PCSERVICOSPEDEFD                 CODCONSTCIVIL  NUMBER(2,0)                             Prestação de Serviços em obra de Construção Civil            OPERACIONAL                        —
PCSERVICOSPEDEFD                CODTIPOSERVICO  VARCHAR2(9) CLASSIFICAÇÃO DE SERVIÇOS PRESTADOS MEDIANTE CESSÃO DE MÃO DE OBRA/EMPREITADA            OPERACIONAL                        —
PCSERVICOSPEDEFD                       SERIENF  VARCHAR2(5)                                               Série na nota fiscal de serviço            OPERACIONAL                        —
PCSERVICOSPEDEFD                       CODCNAE  VARCHAR2(8)                        Código do CNAE do serviço sujeito a incidência da CPRB            OPERACIONAL                        —
PCSERVICOSPEDEFD                  VALORBRUTONF NUMBER(14,2)                                                    Valor bruto da nota fiscal            OPERACIONAL                        —
PCSERVICOSPEDEFD                 VALORMATERIAL NUMBER(14,2)                                             Valor dos Materiais e Equipamento            OPERACIONAL                        —
PCSERVICOSPEDEFD              VALORALIMENTACAO NUMBER(14,2)                                                          Valor da Alimentação            OPERACIONAL                        —
PCSERVICOSPEDEFD               VALORTRANSPORTE NUMBER(14,2)                                                           Valor do Transporte            OPERACIONAL                        —
PCSERVICOSPEDEFD             VALORBASERETENCAO NUMBER(14,2)                                                        Valor base da Retenção            OPERACIONAL                        —
PCSERVICOSPEDEFD                  PERCRETENCAO NUMBER(14,2)                                                        Percentual da Retenção            OPERACIONAL                        —
PCSERVICOSPEDEFD             VALORRETANTESDEDU NUMBER(14,2)               Valor da Retenção antes da Dedução dos Valores da Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD          VALORRETEMPSUBCONTRA NUMBER(14,2)                                    Valor da Retenção da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD                   VALORRETIDO NUMBER(14,2)                                                                  Valor Retido            OPERACIONAL                        —
PCSERVICOSPEDEFD                VALORADICIONAL NUMBER(14,2)                                                               Valor Adicional            OPERACIONAL                        —
PCSERVICOSPEDEFD           VALORSERVAPOS15ANOS NUMBER(14,2)                               Valor do serviço aposentadoria especial 15 anos            OPERACIONAL                        —
PCSERVICOSPEDEFD           VALORSERVAPOS20ANOS NUMBER(14,2)                               Valor do serviço aposentadoria especial 20 anos            OPERACIONAL                        —
PCSERVICOSPEDEFD           VALORSERVAPOS25ANOS NUMBER(14,2)                               Valor do serviço aposentadoria especial 25 anos            OPERACIONAL                        —
PCSERVICOSPEDEFD    VALORRETNAOEFETCONTRATANTE NUMBER(14,2)                 Valor da Retenção que deixou de ser efetuada pelo contratante            OPERACIONAL                        —
PCSERVICOSPEDEFD VALORRETADINAOEFETCONTRATANTE NUMBER(14,2)       Valor da Retenção Adicional que deixou de ser efetuada pelo contratante            OPERACIONAL                        —
PCSERVICOSPEDEFD         NUMINSCSUBCONTRATANTE VARCHAR2(30)                                         Número da inscrição do Subcontratante            OPERACIONAL                        —
PCSERVICOSPEDEFD         SERIENFSUBCONTRATANTE  VARCHAR2(5)                                         Série da NF  da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD          NUMDOCSUBCONTRATANTE VARCHAR2(30)                                 Número do Documento  da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD     DTEMISSAONFSUBCONTRATANTE         DATE                                  Data de emissão NF  da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD    VALORBRUTONFSUBCONTRATANTE NUMBER(14,2)                                         Valor Bruto  da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD    VALORBASERETSUBCONTRATANTE NUMBER(14,2)                           Valor da Base da Retenção  da empresa Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD        VALORRETSUBCONTRATANTE NUMBER(14,2)                                               Valor da Retenção Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD     CODTIPOSERVSUBCONTRATANTE  VARCHAR2(8)                                             Tipo de Serviços da Subcontratada            OPERACIONAL                        —
PCSERVICOSPEDEFD                  TIPOPROCESSO VARCHAR2(30)                                                              Tipo do processo            OPERACIONAL                        —
PCSERVICOSPEDEFD                   NUMPROCESSO VARCHAR2(30)                                                               Número processo            OPERACIONAL                        —
PCSERVICOSPEDEFD                 VALORRETENCAO NUMBER(14,2)                                                             Valor da retenção            OPERACIONAL                        —
PCSERVICOSPEDEFD             CODINDICSUSPENSAO VARCHAR2(14)                                                        código indice supensão            OPERACIONAL                        —
PCSERVICOSPEDEFD               NUMPROCESSOADIC VARCHAR2(30)                                                     número processo adicional            OPERACIONAL                        —
PCSERVICOSPEDEFD              TIPOPROCESSOADIC VARCHAR2(30)                                                       tipo processo adicional            OPERACIONAL                        —
PCSERVICOSPEDEFD         CODINDICSUSPENSAOADIC VARCHAR2(14)                                              código indice supensão adicional            OPERACIONAL                        —
PCSERVICOSPEDEFD            VALORINSSNAORETIDO NUMBER(14,2)                                                      Valor de INSS não retido            OPERACIONAL                        —
PCSERVICOSPEDEFD        HOUVEVALORRETENCAOINSS  VARCHAR2(1)                                                  Houve valor retenção de INSS            OPERACIONAL                        —
PCSERVICOSPEDEFD         CODIGONACIONALDEOBRAS VARCHAR2(12)                                        Informação do código nacional de obras            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*