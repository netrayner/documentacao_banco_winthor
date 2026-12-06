# 📊 Tabela: PCLOGPROMOCAODESCONTOMED

### Estrutura de Colunas e Restrições

                  Tabela                     Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPROMOCAODESCONTOMED                CODDESCONTO   NUMBER(8,0)                              Código do desconto    CHAVE PRIMÁRIA (PK)                        —
PCLOGPROMOCAODESCONTOMED                     CODCLI   NUMBER(9,0)                               Código do Cliente            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                    CODEPTO   NUMBER(6,0)                          Código do Departamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                     CODSEC   NUMBER(6,0)                                 Código da Seção            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               CODCATEGORIA   NUMBER(6,0)                             Código da Categoria            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                    CODPROD   NUMBER(6,0)                               Código do Produto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   PERCDESC  NUMBER(10,4)                          Percentual de Desconto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   DTINICIO          DATE                                     Data Inicio    CHAVE PRIMÁRIA (PK)                        —
PCLOGPROMOCAODESCONTOMED                      DTFIM          DATE                                      Data Final    CHAVE PRIMÁRIA (PK)                        —
PCLOGPROMOCAODESCONTOMED                    CODUSUR   NUMBER(4,0)                                   Código do RCA            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   CODPLPAG   NUMBER(4,0)                    Código do Plano de Pagamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             BASECREDDEBRCA   VARCHAR2(1)                                Usa Déb/Créd RCA            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED            UTILIZADESCREDE   VARCHAR2(1)                           Utiliza Desconto Rede            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  CODFORNEC   NUMBER(6,0)                            Código do Fornecedor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              CODSUPERVISOR   NUMBER(4,0)                            Código do Supervisor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  TIPOVENDA   VARCHAR2(2)                                      Tipo Venda            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  NUMREGIAO   NUMBER(4,0)                                Número da Região            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                CODFUNCLANC   NUMBER(8,0)                   Código Funcionário Lançamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   DATALANC          DATE                              Data do Lançamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                         UF   VARCHAR2(2)                                   UF do Cliente            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                    CODATIV   NUMBER(6,0)                     Código do Ramo de Atividade            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  ORIGEMPED   VARCHAR2(1)                                Origem do Pedido            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   CODPRACA   NUMBER(4,0)                                 Código da Praça            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               CODPRODPRINC   NUMBER(6,0)                     Código do Produto Principal            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                    NUMORCA  NUMBER(10,0)                             Número do Orçamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 TIPOCLIMED   VARCHAR2(2)                       Tipo Cliente Medicamentos            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             PERCDESCFORNEC  NUMBER(10,4)            Percentual de Desconto do Fornecedor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                CLASSEVENDA   VARCHAR2(1)                                    Classe Venda            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             APLICADESCONTO   VARCHAR2(1)                 Aplica Desconto automaticamente            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  TIPOCARGA   VARCHAR2(1)                                      Tipo Carga            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED       CREDITASOBREPOLITICA   VARCHAR2(1)                                 Credita c/c RCA            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                       TIPO   VARCHAR2(1)                                Tipo do desconto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                PERCDESCFIN  NUMBER(10,4)               Percentual de Desconto Financeiro            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              PERDESCFORNEC  NUMBER(10,4)                            Perc Desc Fornecedor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              ALTERAPTABELA   VARCHAR2(1)                                Alterar P Tabela            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED        TIPOAPLICDESCONTOCB   VARCHAR2(1)                      Tipo Aplicação Desconto CB            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  CODPRODCB   NUMBER(6,0)                               Código Produto CB            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED PERCCCOMPROFISSIONALMINIMO   NUMBER(8,4)                Percentual Comissão Profissional            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 DTEXCLUSAO          DATE                                Data da Exclusão    CHAVE PRIMÁRIA (PK)                        —
PCLOGPROMOCAODESCONTOMED            CODFUNCEXCLUSAO   NUMBER(8,0)                  Código Funcionário da Exclusão            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               DATAULTALTER          DATE                           Data última alteração            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED            CODFUNCULTALTER   NUMBER(8,0)                    Código funcionário alteração            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                AREAATUACAO   VARCHAR2(1)                                    Área atuação            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED         QTDEMAXIMAPOLITICA  NUMBER(10,4)                            Qtde Máxima Política            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  CODFILIAL   VARCHAR2(2)                                Código da filial            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED           QTDEMAXIMAPEDIDO  NUMBER(10,4)                              Qtde máxima pedido            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   CODGRUPO  NUMBER(10,0)                                 Código do grupo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             APENASPLPAGMAX   VARCHAR2(1)                   Apenas plano pagamento máximo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 PERCOMMINT  NUMBER(10,4)         Percentual de comissão vendedor interno            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  PERCOMREP  NUMBER(10,4)                   Percentual de comissão do rca            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  PERCOMEXT  NUMBER(10,4)      Percentual de comissão do vendedor externo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED  APLICADESCSIMPLESNACIONAL   VARCHAR2(1)                Aplica desconto simples nacional            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   CODMARCA   NUMBER(8,0)                                 Código da Marca            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                    CODREDE   NUMBER(4,0)                                  Código da Rede            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED     CONSIDERACALCGIROMEDIC   VARCHAR2(1)     Considera no cálculo do giro do medicamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED           CODIDENTIFICADOR  NUMBER(10,0)                            Código identificador            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  PRECOFIXO  NUMBER(10,4)                                      Preço Fixo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 CODCLICONV   NUMBER(8,0)                             Código Cliente CONV            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED            QTDEMINDESCONTO   NUMBER(8,0)                            Qtde mínima desconto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               SUBCATEGORIA   NUMBER(8,0)                          Código da subcategoria            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                FISCALCAIXA   VARCHAR2(1)                                    Fiscal Caixa            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               CODGRUPOREST   NUMBER(6,0)                    Código do grupo de restrição            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              TIPOGRUPOREST   VARCHAR2(2)                            Tipo grupo restrição            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                PERCDESCMAX  NUMBER(10,4)                    Percentual de desconto máxim            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                      QTINI  NUMBER(10,4)                               Quantidade mínima            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                      QTFIM  NUMBER(10,4)                                Quantidade final            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  VLRMINIMO  NUMBER(18,6)                                    Valor Mínimo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  VLRMAXIMO  NUMBER(18,6)                                    Valor máximo            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               TIPODESCONTO   VARCHAR2(1)                                   Tipo Desconto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                CODAUXILIAR  NUMBER(20,0)                                      Código EAN            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 CLASSEPROD   VARCHAR2(1)                                  Classe Produto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED          QTDAPLICACOESDESC  NUMBER(10,4)                        Qtde aplicações desconto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED           QTMINESTPARADESC  NUMBER(10,4)                             Qt minima para desc            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              CODDESCONTOID  NUMBER(16,0)                              Código desconto ID            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             CODPROMOCAOMED   NUMBER(9,0)              Código da Promoção de Medicamentos            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               CODLINHAPROD   NUMBER(6,0)                      Código da Linha de Produto            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED    TIPOPOLITICAPROMOCAOMED   VARCHAR2(1)                    Tipo de política da promoção            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED INICIOINTERVALOPROMOCAOMED  NUMBER(10,4)                   Inicio intervalo promoção MED            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED    FIMINTERVALOPROMOCAOMED  NUMBER(10,4)             Fim intervalo promoção medicamentos            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED   PARTICIPACOMISSGARANTIDA   VARCHAR2(1)                 Participa da comissão garantida            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED            PERCDESCBASERCA  NUMBER(10,4)              Percentual desconto sobre pbaserca            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED            PERCBONIFICMERC  NUMBER(10,4)         Percentual de bonificação de mercadoria            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED              PERCMARKUPMED  NUMBER(10,4)            Percentual de markup de medicamentos            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 PERCFORNEC  NUMBER(10,4)                           Percentual Fornecedor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                  DESCRICAO VARCHAR2(100)                           Descrição da politica            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                   NUMVERBA   NUMBER(8,0)                                 Número da verba            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED             PERCCUSTFORNEC  NUMBER(12,4)             Percentual rebaixa custo fornecedor            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                TIPOENTREGA   VARCHAR2(2)                                    Tipo Entrega            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED       VLDESCCMVPROMOCAOMED  NUMBER(18,6)          Valor desconto rebaixa CMV medicamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED        CODIGOINTEGRACAOWMS  VARCHAR2(20)                           Código Integração WMS            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED               VALORCOTAMED  NUMBER(18,6)                       Valor da Cota Medicamento            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED       PRECOFIXOPROMOCAOMED  NUMBER(18,6)                          Preço Fixo da Promoção            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED       REGRAALTERARDESCONTO   VARCHAR2(1)            Regra de Alteração do Desconto/Preço            OPERACIONAL                        —
PCLOGPROMOCAODESCONTOMED                 QTCOMBOMED  NUMBER(10,4) Quantidade no combo para promoções Kit Variável            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*