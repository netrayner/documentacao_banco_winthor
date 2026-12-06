# 📊 Tabela: PCCAIXA

### Estrutura de Colunas e Restrições

 Tabela                      Coluna  Tipo/Tamanho                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAIXA                    NUMCAIXA   NUMBER(4,0)                                                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCAIXA                   DESCRICAO  VARCHAR2(40)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                     POSICAO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                   CODFUNCCX   NUMBER(8,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                    DTINICIO          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                       DTFIM          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              TIPOIMPRESSORA   VARCHAR2(2)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             PORTAIMPRESSORA   NUMBER(2,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA               NUMSERIEEQUIP  VARCHAR2(30)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                 PORTALEITOR   NUMBER(2,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA            VERSAOIMPRESSORA  VARCHAR2(40)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA          PERMITEABRIRGAVETA   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              GAVETAACOPLADA   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                     TIPOTEF   VARCHAR2(4)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA               PORTALEITORCH   NUMBER(2,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                    VALIDACH   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                   NUMREGIAO   NUMBER(4,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                   CODFILIAL   VARCHAR2(2)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                     NUMOPCX   NUMBER(2,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA        TIPOIMPRESSORACHEQUE   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA      VERSAOIMPRESSORACHEQUE   VARCHAR2(5)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA       PORTAIMPRESSORACHEQUE   NUMBER(2,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              NUMCUPOMABERTO  NUMBER(10,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             NUMCUPOMFECHADO  NUMBER(10,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              DIRATUALIZACAO VARCHAR2(200)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                  DEGUSTACAO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                 TIPOTECLADO   VARCHAR2(5)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                 TIPOBALANCA   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              SALTARLINHATEF   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              MSGCUPOMFISCAL  VARCHAR2(40)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                    ADMISSAO          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              NUMCAIXAFISCAL   NUMBER(4,0)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                      MODELO  VARCHAR2(10)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA         ATUALIZACESTABASICA   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA               ATUALIZAPLANO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             ATUALIZAFORMAPG   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA           ATUALIZAEMPREGADO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA              ATUALIZALAYOUT   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA               ATUALIZASETOR   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA          ATUALIZATRIBUTACAO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             ATUALIZACLIENTE   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA        ATUALIZACLIENTEDTINI          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA        ATUALIZACLIENTEDTFIM          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA                 ATUALIZACFO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             ATUALIZAPRODUTO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA        ATUALIZAPRODUTODTINI          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA        ATUALIZAPRODUTODTFIM          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA      ATUALIZAPRECOEMBALAGEM   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA ATUALIZAPRECOEMBALAGEMDTINI          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA ATUALIZAPRECOEMBALAGEMDTFIM          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA         ATUALIZAPRECOREGIAO   VARCHAR2(1)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA    ATUALIZAPRECOREGIAODTINI          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA    ATUALIZAPRECOREGIAODTFIM          DATE                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             IPSERVIDORSITEF  VARCHAR2(20)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA             CODEMPRESASITEF  VARCHAR2(20)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA               TERMINALSITEF  VARCHAR2(20)                                                                               Sem descrição            OPERACIONAL                        —
PCCAIXA     ATUALIZAPCCOMISSAOPLPAG   VARCHAR2(1)                                         Atualizar comissão progressimo por plano.            OPERACIONAL                        —
PCCAIXA      ATUALIZAPCCOMISSAOUSUR   VARCHAR2(1)                                           Atualizar comissão progressimo por RCA.            OPERACIONAL                        —
PCCAIXA             ITENSCARGAGERAL VARCHAR2(200)                               Itens da carga geral para carga dos dados do caixa.            OPERACIONAL                        —
PCCAIXA            DTPROXCARGAGERAL          DATE                          Indica a data da proxima carga geral dos dados no caixa.            OPERACIONAL                        —
PCCAIXA             DTULTCARGAGERAL          DATE                           Indica a data da ultima carga geral dos dados no caixa.            OPERACIONAL                        —
PCCAIXA           ITENSCARGAPARCIAL VARCHAR2(200)                   Indica os itens da carga parcial para carga dos dados do caixa.            OPERACIONAL                        —
PCCAIXA          DTPROXCARGAPARCIAL          DATE                        Indica a data da proxima carga parcial dos dados no caixa.            OPERACIONAL                        —
PCCAIXA                 DATAINIPARC          DATE                                            Indica a data inicio da carga parcial.            OPERACIONAL                        —
PCCAIXA           DTULTCARGAPARCIAL          DATE                         Indica a data da ultima carga parcial dos dados no caixa.            OPERACIONAL                        —
PCCAIXA                 DATAFIMPARC          DATE                                             Indica a data final da carga parcial.            OPERACIONAL                        —
PCCAIXA                 CODPRODPARC   NUMBER(6,0)                                                  Indica o código produto parcial.            OPERACIONAL                        —
PCCAIXA                  CODCLIPARC   NUMBER(6,0)                                                  Indica o código cliente parcial.            OPERACIONAL                        —
PCCAIXA                USAINDICEECF   VARCHAR2(1)                                                  Indica se utiliza indice no ECF.            OPERACIONAL                        —
PCCAIXA        BITSPORSEGUNDOLEITOR  VARCHAR2(10)                                                     Indica a velocidade do envio.            OPERACIONAL                        —
PCCAIXA           BITSDEDADOSLEITOR  VARCHAR2(10)                                                    Indica a velocidade dos dados.            OPERACIONAL                        —
PCCAIXA              PARIDADELEITOR  VARCHAR2(10)                                                      Indica a paridade do leitor.            OPERACIONAL                        —
PCCAIXA            RESPSITEFTECLADO   VARCHAR2(1)                                                Indica o retorno da transação TEF.            OPERACIONAL                        —
PCCAIXA                    CODBANCO   NUMBER(4,0)                                          Indica o código do banco/caixa checkout.            OPERACIONAL                        —
PCCAIXA             USASUFIXOLEITOR   VARCHAR2(1)                                              Indica se gravação do uso de sufixo.            OPERACIONAL                        —
PCCAIXA       ATUALIZAPRECOFIMVENDA   VARCHAR2(1)                                Indica se utiliza a carga parcial no fim da venda.            OPERACIONAL                        —
PCCAIXA             CONFIRMAR_CARGA   VARCHAR2(1)                                                 Confirmar geração de carga geral.            OPERACIONAL                        —
PCCAIXA               NUMUSUARIOECF   NUMBER(4,0)                                                Indica o número do usuário da ECF.            OPERACIONAL                        —
PCCAIXA                 VERFIRMWARE  VARCHAR2(15)                                                      Indica a versão do firmware.            OPERACIONAL                        —
PCCAIXA              CODNACIONALECF   VARCHAR2(6)                                                  Indica o código nacional do ECF.            OPERACIONAL                        —
PCCAIXA                  DTSWBASICO          DATE                                                 Indica a data do software básico.            OPERACIONAL                        —
PCCAIXA                DTREINICIOOP          DATE                                            Indica a data de reinício da operação.            OPERACIONAL                        —
PCCAIXA                 DTSWUSUARIO          DATE                                             Indica a data de cadastro do usuário.            OPERACIONAL                        —
PCCAIXA                   MODELOECF  VARCHAR2(40)                                                    Modelo de Impressora para NFP.            OPERACIONAL                        —
PCCAIXA            DTPROXATULIZACAO   NUMBER(4,0)                                             Indica a data da proxima atualização.            OPERACIONAL                        —
PCCAIXA            SOLICITARCAVENDA   VARCHAR2(1)                                                               Solicitar RCA Venda            OPERACIONAL                        —
PCCAIXA            POSSUIGUILHOTINA   VARCHAR2(1)                                          Utilização de guilhotina pela impressora            OPERACIONAL                        —
PCCAIXA                   TIPOCAIXA   VARCHAR2(1)                                                                     Tipo de caixa            OPERACIONAL                        —
PCCAIXA                 TIPODECAIXA  VARCHAR2(15)                                                                     Tipo de caixa            OPERACIONAL                        —
PCCAIXA                 PROXNUMNFCE  NUMBER(10,0)                                              Numerador do próximo número de NFCe.            OPERACIONAL                        —
PCCAIXA      PROXNUMFECHAMENTOMOVCX  NUMBER(10,0)                                                   NUMERO DE MOVIMENTO DO OPERADOR            OPERACIONAL                        —
PCCAIXA      PROXNUMNFCEHOMOLOGACAO  NUMBER(10,0)                                                   Próximo número NFCe homologação            OPERACIONAL                        —
PCCAIXA               PROXNUMPEDAUX  NUMBER(10,0)                                                  Próx. Número de pedido auxiliar.            OPERACIONAL                        —
PCCAIXA               TIPODOCFISCAL  VARCHAR2(20)                                                          Tipo de documento Fiscal            OPERACIONAL                        —
PCCAIXA                      NUMSAT   NUMBER(4,0)                                                         Número do cadastro de SAT            OPERACIONAL                        —
PCCAIXA                TIPOOPERACAO   VARCHAR2(1)                                                                   Tipo de uso SAT            OPERACIONAL                        —
PCCAIXA               PROXNUMDOCSAT  NUMBER(10,0)                                                             Próximo num. Doc. SAT            OPERACIONAL                        —
PCCAIXA                 ENDERECOFTP VARCHAR2(200)                                                                      Endereço FTP            OPERACIONAL                        —
PCCAIXA                       PORTA  VARCHAR2(10)                                                        Porta para equipamento SAT            OPERACIONAL                        —
PCCAIXA              ENDERECOUPLOAD VARCHAR2(200)                                                                Endereço de Upload            OPERACIONAL                        —
PCCAIXA            ENDERECODOWNLOAD VARCHAR2(200)                                                              Endereço de Download            OPERACIONAL                        —
PCCAIXA                  USUARIOFTP VARCHAR2(200)                                                                       Usuário FTP            OPERACIONAL                        —
PCCAIXA                    SENHAFTP  VARCHAR2(50)                                                                         Senha FTP            OPERACIONAL                        —
PCCAIXA                 MFADICIONAL   VARCHAR2(1)                                                               MF Adicional do ECF            OPERACIONAL                        —
PCCAIXA               NUMEROUSUARIO   VARCHAR2(4)                                                             Número usuário do ECF            OPERACIONAL                        —
PCCAIXA                  ROTINALANC  VARCHAR2(48)                                                Última rotina que alterou a tabela            OPERACIONAL                        —
PCCAIXA                     TIPOECF  VARCHAR2(10)                                                                       Tipo do ECF            OPERACIONAL                        —
PCCAIXA            NUMSERIEPLACAMAE  VARCHAR2(50)                                  Numero de serie da placa mão da maquina do caixa            OPERACIONAL                        —
PCCAIXA                 NOMEMAQUINA  VARCHAR2(50)                                                   Nome Maquina utilizada no caixa            OPERACIONAL                        —
PCCAIXA         PROXNUMMOVIMENTOPDV  NUMBER(10,0)                                                        NUMERO DE MOVIMENTO DO DPV            OPERACIONAL                        —
PCCAIXA               PROXNUMDOCMFE  NUMBER(10,0)                                                    Numero sequencia documento Mfe            OPERACIONAL                        —
PCCAIXA                      MD5PAF VARCHAR2(200)                                                 Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCCAIXA            PROXIMONUMPEDECF  NUMBER(10,0)                                           Sequencial de numero do pedido do caixa            OPERACIONAL                        —
PCCAIXA          IMPCHEQUEHANDSHAKE  VARCHAR2(15)                                                  Controle fluxo impressora cheque            OPERACIONAL                        —
PCCAIXA         IMPCHEQUEVELOCIDADE  NUMBER(10,0)                                       Velocidade de comunicação impressora cheque            OPERACIONAL                        —
PCCAIXA   NUMCAIXAFISCALCONTIGENCIA   NUMBER(4,0) Valor utilizado para definir o número de série das NFC-e emitidas em contingência            OPERACIONAL                        —
PCCAIXA                 ENDERECOMAC VARCHAR2(100)                                        Endereco MAC da Maquina utilizada no caixa            OPERACIONAL                        —
PCCAIXA               MODELO_LEITOR  VARCHAR2(30)                                                                  Modelo do leitor            OPERACIONAL                        —
PCCAIXA              CODEMPRESAREDE  VARCHAR2(10)                              Codigo de Cadastro da Filial com a adiquirente Rede.            OPERACIONAL                        —
PCCAIXA          IPSERVIDORGATECASH  VARCHAR2(20)                                                           IP do servidor Gatecash            OPERACIONAL                        —
PCCAIXA                     NOMEPDV  VARCHAR2(50)                                                                       Nome do PDV            OPERACIONAL                        —
PCCAIXA              HASHLICENCAPDV VARCHAR2(250)                                                 Assinatura hash da licença do pdv            OPERACIONAL                        —
PCCAIXA                 STATUSSEFAZ   VARCHAR2(3)                                                                   Status da Sefaz            OPERACIONAL                        —
PCCAIXA             ASSINATURACAIXA VARCHAR2(255)                                                                               Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*