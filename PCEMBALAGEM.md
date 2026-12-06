# 📊 Tabela: PCEMBALAGEM

### Estrutura de Colunas e Restrições

     Tabela                        Coluna  Tipo/Tamanho                                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEMBALAGEM                   CODAUXILIAR  NUMBER(20,0)                                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEMBALAGEM                       CODPROD   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                     EMBALAGEM  VARCHAR2(12)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                       UNIDADE   VARCHAR2(2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                        QTUNIT  NUMBER(18,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                       PTABELA  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                        PVENDA  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM               DTULTALTPTABELA          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                DTULTALTPVENDA          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM             CODFUNCALTPTABELA   NUMBER(8,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM              CODFUNCALTPVENDA   NUMBER(8,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    QTMAXVENDA  NUMBER(18,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    MARGEM_ESP   NUMBER(6,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                        MARGEM   NUMBER(6,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                   DTULTALTCOM          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                  EXPORTACAMPO   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                      PRAZOVAL   NUMBER(4,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                     CODFILIAL   VARCHAR2(2)                                                                                        Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCEMBALAGEM                       POFERTA  NUMBER(12,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                   DTOFERTAINI          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                   DTOFERTAFIM          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                 PRECOANTERIOR  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                      EXCLUIDO   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM          PERMITEMULTIPLICACAO   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM              USABALANCATOLEDO   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                 TIPOEMBALAGEM   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                 DTEMISSAOETIQ          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                  QTMINGONDOLA   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                  QTMAXGONDOLA   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                     NUMSEQATU        NUMBER                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    FATORPRECO  NUMBER(20,8)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                 QTMINATACADOF   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                   PTABELAATAC  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    PVENDAATAC  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM             PRECOANTERIORATAC  NUMBER(12,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM               QTMINIMAATACADO  NUMBER(18,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM              QTMINIMAATACADOF  NUMBER(18,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                       ENVIAFV   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                MARGEMATAC_ESP   NUMBER(6,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM           DTULTALTPTABELAATAC          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM            DTULTALTPVENDAATAC          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    MARGEMATAC   NUMBER(6,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                           OBS   VARCHAR2(2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM               MARGEMIDEALATAC   NUMBER(6,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM               DTOFERTAATACINI          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM               DTOFERTAATACFIM          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                   POFERTAATAC  NUMBER(18,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                     PESOBRUTO  NUMBER(20,8)                                                         Indica o Peso Bruto da embalagem.             OPERACIONAL                        —
PCEMBALAGEM                       PESOLIQ  NUMBER(20,8)                                                       Indica o Peso Líquido da embalagem.             OPERACIONAL                        —
PCEMBALAGEM                  ENVIABALANCA   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    QTMULTIPLA   NUMBER(6,0)                                                   Indica a quantidade múltipla embalagem.             OPERACIONAL                        —
PCEMBALAGEM           PERMITEVENDAATACADO   VARCHAR2(1)                                   Indica restrição de venda por embalagem para o Atacado.             OPERACIONAL                        —
PCEMBALAGEM                  DESCRICAOECF  VARCHAR2(40)                                                                Indica a descrição do ECF.             OPERACIONAL                        —
PCEMBALAGEM          ACEITAPRECOREPLICADO   VARCHAR2(1)                                    Indica se a embalagem deve ou não replicação de preço.             OPERACIONAL                        —
PCEMBALAGEM                LAYOUTETIQUETA  VARCHAR2(40)                                                       Definição de layout para embalagem.             OPERACIONAL                        —
PCEMBALAGEM            PERVARIACAOPTABELA  NUMBER(20,8)                                                  Indica o percentual de variação de preço.            OPERACIONAL                        —
PCEMBALAGEM         DTEMISSAOETIQPOFERTAS          DATE                                            Indica a data de emissão da etiqueta de oferta.            OPERACIONAL                        —
PCEMBALAGEM              DTULTALTERSRVPRC          DATE                                            Indica a data da ultima alteração nesta tabela.            OPERACIONAL                        —
PCEMBALAGEM                FATORCONVERSAO  NUMBER(20,8)                                Indica o fator de conversão para o da unidade da embalagem.            OPERACIONAL                        —
PCEMBALAGEM                      UNMEDIDA   VARCHAR2(4)                                     Indica a unidade de medida utilizada para a embalagem.            OPERACIONAL                        —
PCEMBALAGEM         CODFUNCALTPTABELAATAC   NUMBER(8,0)                                  Código Funcionário que alterou o preço de tabela atacado.            OPERACIONAL                        —
PCEMBALAGEM          CODFUNCALTPVENDAATAC   NUMBER(8,0)                                   Código Funcionário que alterou o preço de venda atacado.            OPERACIONAL                        —
PCEMBALAGEM             CODFUNCALTPOFERTA   NUMBER(8,0)                                          Código Funcionário que alterou o preço de oferta.            OPERACIONAL                        —
PCEMBALAGEM         CODFUNCALTPOFERTAATAC   NUMBER(8,0)                                  Código Funcionário que alterou o preço de oferta atacado.            OPERACIONAL                        —
PCEMBALAGEM       PERDESCCARTAOFIDELIDADE   NUMBER(5,2)                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                    ASSINATURA VARCHAR2(255)                                                                               Código MD-5             OPERACIONAL                        —
PCEMBALAGEM             CONTROLEVASILHAME   VARCHAR2(1)                                                                         Controle Vasilhame            OPERACIONAL                        —
PCEMBALAGEM                CODFUNCINATIVO   NUMBER(8,0)                                                          Funcionário desativação embalagem            OPERACIONAL                        —
PCEMBALAGEM                     DTINATIVO          DATE                                                                 Data desativação embalagem            OPERACIONAL                        —
PCEMBALAGEM                  MOTIVOOFERTA  VARCHAR2(60)                                                                           Motivo da oferta            OPERACIONAL                        —
PCEMBALAGEM                      DTULTALT          DATE                                               Data  e hora de última alteração no registro            OPERACIONAL                        —
PCEMBALAGEM                USARESTAURANTE   VARCHAR2(1)                                                               Usa embalagem em restaurante            OPERACIONAL                        —
PCEMBALAGEM       IMPDATAEMBALAGEMBALANCA   VARCHAR2(1)                                                    Exporta data da embalagem para balanças            OPERACIONAL                        —
PCEMBALAGEM                 ENVIAINFNUTRI   VARCHAR2(1)                             Exportar as informações nutricionais da embalagem para balança            OPERACIONAL                        —
PCEMBALAGEM                    PTABELAWEB   NUMBER(8,2)                           Preço futuro que será aplicado ao produto disponibilizado na web            OPERACIONAL                        —
PCEMBALAGEM                     PVENDAWEB   NUMBER(8,2)                         Preço de venda que será aplicado ao produto disponibilizado na web            OPERACIONAL                        —
PCEMBALAGEM                    POFERTAWEB   NUMBER(8,2)                        Preço de oferta que será aplicado ao produto disponibilizado na web            OPERACIONAL                        —
PCEMBALAGEM                DTOFERTAWEBINI          DATE Data do inicio do período de vigência do preço de oferta do produto disponibilizado na web            OPERACIONAL                        —
PCEMBALAGEM                DTOFERTAWEBFIM          DATE             Data do fim do período de vigência da oferta do produto disponibilizado na web            OPERACIONAL                        —
PCEMBALAGEM                   SITUACAOWEB   VARCHAR2(1)                                                                        Situação do Produto            OPERACIONAL                        —
PCEMBALAGEM                  DESCRICAOWEB VARCHAR2(100)                                                                Descrição do Produto na WEB            OPERACIONAL                        —
PCEMBALAGEM                        QTDIAS   NUMBER(3,0)                                                            Qt. Dias para estoque segurança            OPERACIONAL                        —
PCEMBALAGEM       QTFIXAMULTIPLICCHECKOUT   NUMBER(9,3)                                             Quantidade fixa para multiplicação no checkout            OPERACIONAL                        —
PCEMBALAGEM            DTULTALTPTABELAWEB          DATE                                       Data da última alteração do preço de tabela para web            OPERACIONAL                        —
PCEMBALAGEM                        CODCOB   VARCHAR2(4)                                                                         Código da cobrança            OPERACIONAL                        —
PCEMBALAGEM                        CODCLI   NUMBER(6,0)                                                                          Código do cliente            OPERACIONAL                        —
PCEMBALAGEM                 QTEMISSAOETIQ   NUMBER(8,0)                                           Quantidade de etiquetas a emitir desta embalagem            OPERACIONAL                        —
PCEMBALAGEM                CODINFEXTRABAL   NUMBER(6,0)   Informação extra usada para vincular uma receita ao exportar a embalagem para a balança.            OPERACIONAL                        —
PCEMBALAGEM                         TARAF   NUMBER(7,3)                                                                            Tara da balança            OPERACIONAL                        —
PCEMBALAGEM        PERMITEVENDACOMINTERNO   VARCHAR2(1)                                                    Permite venda com código interno - PDV.            OPERACIONAL                        —
PCEMBALAGEM       INDICPESAGEMOBRIGATORIA   VARCHAR2(1)                                                    Indica se a pesagem e obrigatória - PDV            OPERACIONAL                        —
PCEMBALAGEM       INDICPERMITEPORPREVENDA   VARCHAR2(1)                           Indica se o produto só pode ser vendido dentro de uma pré venda.            OPERACIONAL                        —
PCEMBALAGEM    INDICPERMITEDIGITACAOPRECO   VARCHAR2(1)                                                                Permite digitação de preço.            OPERACIONAL                        —
PCEMBALAGEM INDICPERMITEDIGITACAODESCONTO   VARCHAR2(1)                                                             Permite digitação de desconto.            OPERACIONAL                        —
PCEMBALAGEM          INDICGERARCODPESOVAR   VARCHAR2(1)                                                        Permite gerar código peso variável.            OPERACIONAL                        —
PCEMBALAGEM         INDICALERTAQUANTIDADE   VARCHAR2(1)                  Indica se o sistema deve apresentar o alerta de quantidade para operador.            OPERACIONAL                        —
PCEMBALAGEM          INDICPRODUCAOPROPRIA   VARCHAR2(1)                                                                 Indica a produção própria.            OPERACIONAL                        —
PCEMBALAGEM                 CODDIGITAQTDE   VARCHAR2(1)                                                           Permite digitação da quantidade.            OPERACIONAL                        —
PCEMBALAGEM                    PTABELAANT  NUMBER(12,3)                                                                      Preço futuro anterior            OPERACIONAL                        —
PCEMBALAGEM                PTABELAATACANT  NUMBER(12,3)                                                              Preço futuro atacado anterior            OPERACIONAL                        —
PCEMBALAGEM                  PVENDAWEBANT  NUMBER(18,6)                                                     Preço venda web anterior da embalagem.            OPERACIONAL                        —
PCEMBALAGEM                 PTABELAWEBANT  NUMBER(18,6)                                                                 Preço futuro web anterior.            OPERACIONAL                        —
PCEMBALAGEM                      PCOMINT1   NUMBER(6,2)                                                    Taxa de comissão para vendedor interno.            OPERACIONAL                        —
PCEMBALAGEM                      PCOMEXT1   NUMBER(6,2)                                                    Taxa de comissão para vendedor externo.            OPERACIONAL                        —
PCEMBALAGEM                      PCOMREP1   NUMBER(6,2)                                                       Taxa de comissão para representante.            OPERACIONAL                        —
PCEMBALAGEM                  BEBALCOOLICA   VARCHAR2(1)                                            Definição de Item como bebida alcoolica ou não.            OPERACIONAL                        —
PCEMBALAGEM            DTAPLICPRECOVAREJO          DATE                                                Data de agendamento de preço futuro varejo.            OPERACIONAL                        —
PCEMBALAGEM              DTAPLICPRECOATAC          DATE                                               Data de agendamento de preço futuro atacado.            OPERACIONAL                        —
PCEMBALAGEM           INDCVENDECODINTERNO   VARCHAR2(1)                                                         Permite vender com código interno.            OPERACIONAL                        —
PCEMBALAGEM                 SOCIOTORCEDOR   VARCHAR2(1)                                                                   Embalagem sócio torcedor            OPERACIONAL                        —
PCEMBALAGEM           DESTINOOFERTAVAREJO   VARCHAR2(2)                                 Define para onde será aplicado o preço de oferta de varejo            OPERACIONAL                        —
PCEMBALAGEM             DESTINOOFERTAATAC   VARCHAR2(2)                                Define para onde será aplicado o preço de oferta de atacado            OPERACIONAL                        —
PCEMBALAGEM                       GIROMES  NUMBER(16,3)                                                                      Giro mês da embalagem            OPERACIONAL                        —
PCEMBALAGEM                  GIROMEDIODIA  NUMBER(16,3)                                                                Giro médio dia da embalagem            OPERACIONAL                        —
PCEMBALAGEM                  DTULTALTGIRO          DATE                                                           Data da última alteração de giro            OPERACIONAL                        —
PCEMBALAGEM            ENVIATELEMARKETING   VARCHAR2(1)                                                                        Envia telemarketing            OPERACIONAL                        —
PCEMBALAGEM              ENVIAFRENTECAIXA   VARCHAR2(1)                                                                      Envia frente de caixa            OPERACIONAL                        —
PCEMBALAGEM            IMPRIMERESTAURANTE   VARCHAR2(1)                                                                        Imprime restaurante            OPERACIONAL                        —
PCEMBALAGEM                        ALTURA  NUMBER(20,8)                                                                        Altura da embalagem            OPERACIONAL                        —
PCEMBALAGEM                       LARGURA  NUMBER(20,8)                                                                       Largura da embalagem            OPERACIONAL                        —
PCEMBALAGEM                   COMPRIMENTO  NUMBER(20,8)                                                                   Comprimento da embalagem            OPERACIONAL                        —
PCEMBALAGEM                        VOLUME  NUMBER(20,8)                                                                        Volume da embalagem            OPERACIONAL                        —
PCEMBALAGEM         OBRIGALEITURACODBARRA   VARCHAR2(1)                                            Obriga leitura de código de barras da embalagem            OPERACIONAL                        —
PCEMBALAGEM          IMPRESSAORESTAURANTE   VARCHAR2(1)                                                             Permite impressão restaurante.            OPERACIONAL                        —
PCEMBALAGEM                PRODUTOCOZINHA   VARCHAR2(1)                                                          Informa se é producao de cozinha.            OPERACIONAL                        —
PCEMBALAGEM                  TEMPOPREPARO   NUMBER(5,0)                                            Tempo de Preparo no caso de produto de cozinha.            OPERACIONAL                        —
PCEMBALAGEM                   TEMPOALERTA   NUMBER(5,0)                              Tempo de alerta para o preparo no caso de produto de cozinha.            OPERACIONAL                        —
PCEMBALAGEM      PERMITEIMPRESSAOETIQUETA   VARCHAR2(1)                               Flag para indicar se embalagem permite impressão de Etiqueta            OPERACIONAL                        —
PCEMBALAGEM          USAECOMMERCEUNILEVER   VARCHAR2(1)                    Valida se a embalagem será enviada ou não para o e-commerce da Unilever            OPERACIONAL                        —
PCEMBALAGEM                        MD5PAF VARCHAR2(200)                                                          Assinatura MD5 do registro do PAF            OPERACIONAL                        —
PCEMBALAGEM          USAETIQUETAANTIFURTO   VARCHAR2(1)                                               INDICA SE PRODUTO POSSUI ETIQUETA ANTI-FURTO            OPERACIONAL                        —
PCEMBALAGEM         ACEITAMARGEMREPLICADA       CHAR(1)                                               Define se aceita ou não replicação de margem            OPERACIONAL                        —
PCEMBALAGEM                 ENVIAPENTREGA       CHAR(1)                                  Valor para definir se o produto é ou não a pronta entrega            OPERACIONAL                        —
PCEMBALAGEM                   INFOPRODWEB          CLOB                                                                 Informações do Produto WEB            OPERACIONAL                        —
PCEMBALAGEM                     IDCIASHOP  NUMBER(10,0)                                               Indentificador do embalagem vindo do ciashop            OPERACIONAL                        —
PCEMBALAGEM              PRODSEMCODBARRAS       CHAR(1)       Define se o produto tem ou não código de barras para listagem de embalagens no Caixa            OPERACIONAL                        —
PCEMBALAGEM    PERMITEVENDACRTALIMENTACAO   VARCHAR2(1)                    Define se permite ou não vender o produto utilizando cartão alimentação            OPERACIONAL                        —
PCEMBALAGEM       QTDVIASIMPRESSAOCOZINHA   NUMBER(8,0)     Quantidade de vias de impressão para embalagens que utilizam a opção "Produto Cozinha"            OPERACIONAL                        —
PCEMBALAGEM            JUSTIFICATIVAPRECO  VARCHAR2(50)                                                        JUSTIFICATIVA DE ALTERACAO DE PRECO            OPERACIONAL                        —
PCEMBALAGEM                CODFRACIONADOR   VARCHAR2(4)                                                                      Código do Fracionador            OPERACIONAL                        —
PCEMBALAGEM           CODAUXILIARANTERIOR  NUMBER(20,0)                                          Código auxiliar que possuía antes de ser editado.            OPERACIONAL                        —
PCEMBALAGEM                    DTMXSALTER          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCEMBALAGEM                ENVIAECOMMERCE   VARCHAR2(1)                                                                E enviado para o e commerce            OPERACIONAL                        —
PCEMBALAGEM                ATIVOECOMMERCE   VARCHAR2(1)                                                               Está ativo para o e-commerce            OPERACIONAL                        —
PCEMBALAGEM           CODFILIALINTEGRACAO   NUMBER(3,0)                                                             Código da filial de integração            OPERACIONAL                        —
PCEMBALAGEM                     DTALTERC5  TIMESTAMP(6)                                                                          Data de alteração            OPERACIONAL                        —
PCEMBALAGEM                    DTCADASTRO  TIMESTAMP(6)                                                                           Data de cadastro            OPERACIONAL                        —
PCEMBALAGEM              DTULALTERINTEGRA  TIMESTAMP(6)                                                                             Data alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*