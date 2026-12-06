# 📊 Tabela: PCORCAVENDAICANC

### Estrutura de Colunas e Restrições

          Tabela              Coluna  Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCORCAVENDAICANC             NUMORCA  NUMBER(10,0)                                                 Número orçamento            OPERACIONAL                        —
PCORCAVENDAICANC             CODPROD   NUMBER(6,0)                                                   Código produto            OPERACIONAL                        —
PCORCAVENDAICANC              NUMSEQ  NUMBER(20,0)                                              Número de sequencia            OPERACIONAL                        —
PCORCAVENDAICANC              PVENDA  NUMBER(19,6)                                                   Preço de venda            OPERACIONAL                        —
PCORCAVENDAICANC             PTABELA  NUMBER(19,6)                                                  Preço de tabela            OPERACIONAL                        —
PCORCAVENDAICANC                  QT  NUMBER(20,6)                                                       Quantidade            OPERACIONAL                        —
PCORCAVENDAICANC         CODAUXILIAR  NUMBER(16,0)                               Código de barras de uma embalagem.            OPERACIONAL                        —
PCORCAVENDAICANC               CODST   NUMBER(4,0)                            Código da situação tributária do item            OPERACIONAL                        —
PCORCAVENDAICANC          DTABERTURA          DATE                                                   Data abertura.            OPERACIONAL                        —
PCORCAVENDAICANC        NUMFICHAORIG  NUMBER(10,0)                                          Número de ficha origem.            OPERACIONAL                        —
PCORCAVENDAICANC        NUMFICHADEST  NUMBER(10,0)                                         Número de ficha destino.            OPERACIONAL                        —
PCORCAVENDAICANC         NUMORCADEST  NUMBER(10,0)                                        Número orçamento destino.            OPERACIONAL                        —
PCORCAVENDAICANC            DATACANC          DATE                                               Data cancelamento.            OPERACIONAL                        —
PCORCAVENDAICANC         CODFUNCCANC   NUMBER(8,0)                                 Código funcionário cancelamento.            OPERACIONAL                        —
PCORCAVENDAICANC    CODSUPERVLIBCANC   NUMBER(8,0)                 Supervisor que autorizou o cancelamento do item.            OPERACIONAL                        —
PCORCAVENDAICANC  IMPRIMERESTAURANTE   VARCHAR2(1)                          Embalagem permite impressão restaurante            OPERACIONAL                        —
PCORCAVENDAICANC IMPRESSORESTAURANTE   VARCHAR2(1)                                      Status de impressão do item            OPERACIONAL                        —
PCORCAVENDAICANC       CODGARCOMCANC   NUMBER(8,0) Código do garçom responsável pelo cancelamento de itens e mesas.            OPERACIONAL                        —
PCORCAVENDAICANC          TIPOCANCEL   VARCHAR2(1)                                             Tipo de cancelamento            OPERACIONAL                        —
PCORCAVENDAICANC           CODFILIAL   VARCHAR2(2)                                                 Código da filial            OPERACIONAL                        —
PCORCAVENDAICANC              CODIMP   NUMBER(6,0)                                       Cód. Cadastro de Impressão            OPERACIONAL                        —
PCORCAVENDAICANC     NUMSEQIMPRESSAO   NUMBER(6,0)                                Núm. Sêq de Impressâo Restaurante            OPERACIONAL                        —
PCORCAVENDAICANC          MOTIVOCANC VARCHAR2(120)                                           Motivo de cancelamento            OPERACIONAL                        —
PCORCAVENDAICANC          ROTINALANC  VARCHAR2(48)                               Última rotina que alterou a tabela            OPERACIONAL                        —
PCORCAVENDAICANC    DTENVIOSERVCARGA          DATE                           Data de envio para o servidor de carga            OPERACIONAL                        —
PCORCAVENDAICANC            SITUACAO  VARCHAR2(20)              Situação do item se e cancelamento ou transferencia            OPERACIONAL                        —
PCORCAVENDAICANC              MD5PAF VARCHAR2(200)                                   Hash das informações do PAFECF            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*