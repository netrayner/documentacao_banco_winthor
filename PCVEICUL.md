# 📊 Tabela: PCVEICUL

### Estrutura de Colunas e Restrições

  Tabela              Coluna  Tipo/Tamanho                                                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVEICUL          CODVEICULO   NUMBER(4,0)                                                                                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVEICUL           DESCRICAO  VARCHAR2(40)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL               PLACA  VARCHAR2(10)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL               MARCA  VARCHAR2(20)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL            QTPALETE   NUMBER(4,0)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL              VOLUME  NUMBER(10,4)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL         PESOCARGAKG  NUMBER(10,2)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL        PESOCARGAKG2  NUMBER(10,2)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL            SITUACAO   VARCHAR2(1)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL         TIPOVEICULO   VARCHAR2(1)                                                                                                             Tipo veiculo            OPERACIONAL                        —
PCVEICUL             PROPRIO   VARCHAR2(1)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL           CODFILIAL   VARCHAR2(2)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL       VALORKMRODADO  NUMBER(10,4)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL              ALTURA  NUMBER(10,3)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL             LARGURA  NUMBER(10,3)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL         COMPRIMENTO  NUMBER(10,3)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL            VLDIARIA  NUMBER(10,2)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL                 OBS  VARCHAR2(50)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL       CODFUNCALTSIT   NUMBER(8,0)                                                                                                                      Sem descrição            OPERACIONAL                        —
PCVEICUL           RASTREADO   VARCHAR2(1) Campo (S ou N), para indicar se a rota possui rastreamento, caso esteja marcada (S), na montagem de carga ou faturamento            OPERACIONAL                        —
PCVEICUL      CODLOCALIZACAO   NUMBER(8,0)      Indica a localização do veículo, que poderá ser alterado no cadastro, no registro de saída ou entrada de veículos.             OPERACIONAL                        —
PCVEICUL             MEDIAKM  NUMBER(12,2)                                                                        Valor médio de quilômetros rodados pelo veículo.             OPERACIONAL                        —
PCVEICUL           KMINICIAL  NUMBER(12,2)        Quilometragem do veículo no momento da sua compra. Usado para ter noção da quantidade de quilômetros já rodados.             OPERACIONAL                        —
PCVEICUL             KMATUAL  NUMBER(12,2)                                                                                         Quilometragem atual do veículo.             OPERACIONAL                        —
PCVEICUL             QTEIXOS   NUMBER(2,0)                                                                              Quantidade de eixos existentes no veículo.             OPERACIONAL                        —
PCVEICUL             QTRODAS   NUMBER(2,0)                                                                                         Quantidade de rodas do veículo.             OPERACIONAL                        —
PCVEICUL           QTTANQUES   NUMBER(2,0)                                                                        Quantidade de tanques de combustível no veículo.             OPERACIONAL                        —
PCVEICUL            QTLITROS   NUMBER(6,2)                                                               Capacidade de litros do tanque de combustível do veículo.             OPERACIONAL                        —
PCVEICUL           ULTVIAGEM   NUMBER(6,0)                                                             Número do Carregamento da última viagem feita pelo veículo.             OPERACIONAL                        —
PCVEICUL              CHASSI  VARCHAR2(25)                                                                                            Código do Chassi do veículo.             OPERACIONAL                        —
PCVEICUL                 COR  VARCHAR2(20)                                                                                            Descrição da Cor do veículo.             OPERACIONAL                        —
PCVEICUL                OBS2 VARCHAR2(120)                                                              Espaço para informar observações diversas sobre o veículo.             OPERACIONAL                        —
PCVEICUL        CODROTAPRINC   NUMBER(4,0)                                                                                       Indica o código da rota principal.            OPERACIONAL                        —
PCVEICUL          PRIORIDADE   NUMBER(2,0)                                                                                         Indica prioridade de utilização.            OPERACIONAL                        —
PCVEICUL    NOMEPROPRIETARIO VARCHAR2(150)                                                                                Indica nome/razão social do proprietário.            OPERACIONAL                        —
PCVEICUL                ANTT  VARCHAR2(20)                                                                               Agência nacional de transporte terrestres.            OPERACIONAL                        —
PCVEICUL           CODFORNEC   NUMBER(6,0)                                                                             Cód. da transportadora vinculada ao veículo.            OPERACIONAL                        —
PCVEICUL              VLFIXO  NUMBER(12,2)                                                                                                     Vl. fixo de entrega.            OPERACIONAL                        —
PCVEICUL               VLPED  NUMBER(12,2)                                                                                               Vl. de entrega por pedido.            OPERACIONAL                        —
PCVEICUL             VALORKG  NUMBER(18,6)                                                                                          Valor pago por kilo de produto.            OPERACIONAL                        —
PCVEICUL         CODIGORNTRC  VARCHAR2(30)                                                                                             Registro Nacional de Transp.            OPERACIONAL                        —
PCVEICUL      UFPLACAVEICULO   VARCHAR2(2)                                                                                                  UF da placa do veículo.            OPERACIONAL                        —
PCVEICUL  CIDADEPLACAVEICULO  VARCHAR2(30)                                                                                              Cidade da placa do veículo.            OPERACIONAL                        —
PCVEICUL  CGCCPFPROPRIETARIO  VARCHAR2(15)                                                                             Indica o número do CNPJ/CPF do proprietário.            OPERACIONAL                        —
PCVEICUL        TIPOVEICULO2   VARCHAR2(2)                                                                                                             Tipo veiculo            OPERACIONAL                        —
PCVEICUL        TIPOVEICUEDI   NUMBER(3,0)                                                                                             Tipo de veiculo (EDI Fiscal)            OPERACIONAL                        —
PCVEICUL             RENAVAM  VARCHAR2(11)                                                                                                       Renavam do veiculo            OPERACIONAL                        —
PCVEICUL          TIPORODADO   VARCHAR2(2)                                                                                                           Tipo de rodado            OPERACIONAL                        —
PCVEICUL      TIPOCARROCERIA   VARCHAR2(2)                                                                                                       Tipo da carroceria            OPERACIONAL                        —
PCVEICUL      IEPROPRIETARIO  VARCHAR2(14)                                                                                       Inscrição Estadual do proprietario            OPERACIONAL                        —
PCVEICUL      UFPROPRIETARIO   VARCHAR2(2)                                                                                                       UF do proprietario            OPERACIONAL                        —
PCVEICUL    TIPOPROPRIETARIO   NUMBER(1,0)                                                                                                     Tipo do proprietario            OPERACIONAL                        —
PCVEICUL IDINTEGRACAOMYFROTA           RAW                                                                                    Identifica a integração com My Frota.            OPERACIONAL                        —
PCVEICUL      CODTIPOVEICULO   NUMBER(3,0)                                                                       Código do tipo de veiculo para Custo de Transporte            OPERACIONAL                        —
PCVEICUL         COMBUSTIVEL  VARCHAR2(10)                                                                Qual o combustivel do veículo: Gasolina, Diesel ou Álcool            OPERACIONAL                        —
PCVEICUL    COMBUSTIVELATIVO   VARCHAR2(1)                                                                  Informa se o combústivel é Ativo ("S") ou Inativo ("N")            OPERACIONAL                        —
PCVEICUL       CONSUMOPADRAO   NUMBER(6,3)                                                                                          Consumo estimado para o veículo            OPERACIONAL                        —
PCVEICUL   CONTROLEACUMULADO  NUMBER(10,1)                                                                                        Informa o controle de combustivel            OPERACIONAL                        —
PCVEICUL   CONTROLEDECONSUMO   VARCHAR2(1)                                                                                    Se utiliza controle de consumo ou não            OPERACIONAL                        —
PCVEICUL  DATAINICIOCONTROLE          DATE                                                                                    Data de inicio do controle de consumo            OPERACIONAL                        —
PCVEICUL  CONTROLEUSOINICIAL  NUMBER(10,1)                                                                                               Valor de inicio do consumo            OPERACIONAL                        —
PCVEICUL    HODOMETROINICIAL  NUMBER(10,1)                                                                                                     Kilometragem inicial            OPERACIONAL                        —
PCVEICUL       TIPODECONSUMO  VARCHAR2(30)                                                                                               Tipo de consumo do veículo            OPERACIONAL                        —
PCVEICUL     RETERFRETEAUTON   VARCHAR2(1)                                          Flag para determinar se haverá retenção de imposto autônomo no serviço de frete            OPERACIONAL                        —
PCVEICUL         IDSOFITVIEW  VARCHAR2(20)                                                                                  Indica o código do veículo na SofitView            OPERACIONAL                        —
PCVEICUL DTULTALTERSOFITVIEW          DATE                                                                Indica a data que o veículo foi integrado com a SofitView            OPERACIONAL                        —
PCVEICUL DTEXCLUSAOSOFITVIEW          DATE                                                                   Indica a data que o veículo foi inativado na SofitView            OPERACIONAL                        —
PCVEICUL          DTMXSALTER          DATE                                                                                                                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*