# 📊 Tabela: PCBONUSI

### Estrutura de Colunas e Restrições

  Tabela                    Coluna  Tipo/Tamanho                                                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBONUSI                  NUMBONUS  NUMBER(10,0)                                                                  Descricao coluna NUMBONUS            OPERACIONAL                        —
PCBONUSI                   CODPROD   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                      QTNF  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                 QTENTRADA  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                ENDERECADO   VARCHAR2(1)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                DTVALIDADE          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                 CODFORNEC   NUMBER(9,0)                                                                 Descricao coluna CODFORNEC            OPERACIONAL                        —
PCBONUSI                   CODEPTO   NUMBER(6,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                   QTSAIDA  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                  QTESTGER  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                DTULTSAIDA          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                  QTAVARIA  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                   NUMBONO   NUMBER(8,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI               PERCINTEIRO   NUMBER(6,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI              PERCQUEBRADO   NUMBER(6,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI              PERCIMPUREZA   NUMBER(6,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI              PERCVERMELHO   NUMBER(6,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI               PERCUMIDADE   NUMBER(6,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                 CODMOTIVO   NUMBER(4,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                   NUMLOTE  VARCHAR2(15)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                   QTFALTA  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                 QTEXCESSO  NUMBER(20,6)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI               DIVERGENCIA   VARCHAR2(2)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI            OBSDIVERGENCIA VARCHAR2(300)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI           TIPODIVERGENCIA   NUMBER(4,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI CODFUNCSOLUCAODIVERGENCIA   NUMBER(8,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI      DTSOLUCAODIVERGENCIA          DATE                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI                 CONFERIDA   VARCHAR2(1)                                                                 Utilizado na rotina 1799.             OPERACIONAL                        —
PCBONUSI                QTAVARIANF  NUMBER(16,3)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI       TOLERANCIASHELFLIFE   NUMBER(4,0)                                                                                        Sem descrição            OPERACIONAL                        —
PCBONUSI       QTBLOQUEADALIBERADA   VARCHAR2(1)                                                             Quantidade bloqueada liberada.            OPERACIONAL                        —
PCBONUSI            DATAFABRICACAO          DATE                                                       Indica a data de fabricação do item.            OPERACIONAL                        —
PCBONUSI                    NUMSEQ  NUMBER(20,0)                                                                        NÚmero de Sequencia            OPERACIONAL                        —
PCBONUSI           QTDEPECAPESAGEM   NUMBER(8,0)                                                                     Qtde. peças na pesagem            OPERACIONAL                        —
PCBONUSI          VALORTARAPORPECA  NUMBER(18,6)                                                                     Valor da tara por peça            OPERACIONAL                        —
PCBONUSI                 NUMLOTENF  VARCHAR2(15)                                                          Lote origninal da nota de entrada            OPERACIONAL                        —
PCBONUSI               QTENTRADACX  NUMBER(20,6)                                                            Quantidade de entrada de caixas            OPERACIONAL                        —
PCBONUSI                QTAVARIACX  NUMBER(20,6)                                                     Quantidade de avaria em caixa no bônus            OPERACIONAL                        —
PCBONUSI                   QTENTCX  NUMBER(20,6)                                                               Quantidade em caixa no bônus            OPERACIONAL                        —
PCBONUSI                   QTENTUN  NUMBER(20,6)                                                             Quantidade em unidade no bônus            OPERACIONAL                        —
PCBONUSI                QTAVARIAUN  NUMBER(20,6)                                                   Quantidade de avaria em unidade no bônus            OPERACIONAL                        —
PCBONUSI                   EANCONF  NUMBER(20,0)                                                                        Código de Barra EAN            OPERACIONAL                        —
PCBONUSI                   DUNCONF  NUMBER(20,0)                                                                       Código de barras DUN            OPERACIONAL                        —
PCBONUSI                LASTROCONF  NUMBER(10,4)                                                                                     Lastro            OPERACIONAL                        —
PCBONUSI                CAMADACONF  NUMBER(10,4)                                                                                     Camada            OPERACIONAL                        —
PCBONUSI              QTTOTPALCONF   NUMBER(8,2)                                                                           Total de paletes            OPERACIONAL                        —
PCBONUSI           DADOSLOGISTICOS   VARCHAR2(1) Informa se está ou não correto as informações de acordo com os dados logísticos do produto            OPERACIONAL                        —
PCBONUSI           NUMVIASETIQUETA   NUMBER(2,0)                                                     Número de vias da emissão de etiquetas            OPERACIONAL                        —
PCBONUSI              CODAGREGACAO  VARCHAR2(20)                                                               Chave para rastreio do bonus            OPERACIONAL                        —
PCBONUSI                NUMLOTEFAB  VARCHAR2(20)                                                                         Lote do fabricante            OPERACIONAL                        —
PCBONUSI             NUMLOTEFORNEC  VARCHAR2(20)                                                                         Lote do fornecedor            OPERACIONAL                        —
PCBONUSI               CODDEPOSITO  NUMBER(10,0)                                Código do depósito onde o estoque esta armazenado na filial            OPERACIONAL                        —
PCBONUSI            QTAVARIADIGITA  NUMBER(20,6)                                                              Quantidade de Avaria Digitado            OPERACIONAL                        —
PCBONUSI            ITEMDESDOBRADO   VARCHAR2(1)                                                 Indica se o item foi desdobrado nova linha            OPERACIONAL                        —
PCBONUSI       TIPOEMBALAGEMPEDIDO   VARCHAR2(1)                                                        Tipo de embalagem do pedido(M ou V)            OPERACIONAL                        —
PCBONUSI TRANSACAONOTADESDOBRALOTE  NUMBER(10,0)                                                        NÚMERO TRANSAÇÃO DESDOBRAMENTO LOTE            OPERACIONAL                        —
PCBONUSI             ID_PCBONUSINF  VARCHAR2(50)                                                           ROWID da PCBONUSI original da NF            OPERACIONAL                        —
PCBONUSI                  QTNFORIG  NUMBER(20,6)                                                    Quantidade original da nota de entrada.            OPERACIONAL                        —
PCBONUSI                 CODAVARIA   NUMBER(8,0)                                                           Codigo de avaria da pcprodavaria            OPERACIONAL                        —
PCBONUSI           CODFORNECAVARIA   NUMBER(6,0)                                                     Código do fonecedor da avaria do bonus            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*