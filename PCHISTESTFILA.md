# 📊 Tabela: PCHISTESTFILA

### Estrutura de Colunas e Restrições

       Tabela                    Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTESTFILA                 CODFILIAL  VARCHAR2(2)                                                                               Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTFILA                   CODPROD  NUMBER(6,0)                                                                              Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTFILA                      DATA         DATE                                                  Data do dia de processamento da PCHISTESTFILA    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTFILA                     QTEST NUMBER(22,8)                                                                 Quantidade do estoque contábil            OPERACIONAL                        —
PCHISTESTFILA                  QTESTGER NUMBER(22,8)                                                                Quantidade do estoque gerencial            OPERACIONAL                        —
PCHISTESTFILA                 CUSTOCONT NUMBER(18,6)                                                                      Custo contábil do produto            OPERACIONAL                        —
PCHISTESTFILA                 CUSTOREAL NUMBER(18,6)                                                                          Custo real do produto            OPERACIONAL                        —
PCHISTESTFILA                  CUSTOFIN NUMBER(18,6)                                                                    Custo financeiro do produto            OPERACIONAL                        —
PCHISTESTFILA                  CUSTOREP NUMBER(18,6)                                                                             Custo de reposição            OPERACIONAL                        —
PCHISTESTFILA               CUSTOULTENT NUMBER(18,6)                                                                        Custo da ultima entrada            OPERACIONAL                        —
PCHISTESTFILA                   VLVENDA NUMBER(14,2)                                                                      Valor de venda do produto            OPERACIONAL                        —
PCHISTESTFILA               VLCUSTOREAL NUMBER(14,2)                                                                 Valor do custo real do produto            OPERACIONAL                        —
PCHISTESTFILA                VLCUSTOFIN NUMBER(14,2)                                                           Valor do custo financeiro do produto            OPERACIONAL                        —
PCHISTESTFILA               VALORULTENT NUMBER(18,6)                                                             Valor da ultima entrada do produto            OPERACIONAL                        —
PCHISTESTFILA                CUSTODOLAR NUMBER(18,6)                                                                                 Custo do dolar            OPERACIONAL                        —
PCHISTESTFILA            CUSTOREALSEMST NUMBER(18,6)                                                                              Custo real sem ST            OPERACIONAL                        —
PCHISTESTFILA            CUSTOULTENTMED NUMBER(18,6)                                                        Custo da ultima entrada do medicamentos            OPERACIONAL                        —
PCHISTESTFILA         CUSTOULTPEDCOMPRA NUMBER(18,6)                                                    Custo da ultima entrada do pedido de compra            OPERACIONAL                        —
PCHISTESTFILA            VALORULTENTMED NUMBER(18,6)                                                         Valor da ultima entrada do medicamento            OPERACIONAL                        —
PCHISTESTFILA                      VLST NUMBER(18,6)                                                                         Valor do st do produto            OPERACIONAL                        —
PCHISTESTFILA                  QTRESERV NUMBER(22,8)                                                                Quantidade reservada do produto            OPERACIONAL                        —
PCHISTESTFILA               QTBLOQUEADA NUMBER(16,3)                                                                Quantidade bloqueada do produto            OPERACIONAL                        —
PCHISTESTFILA                 QTINDENIZ NUMBER(16,3)                                                                 Quantidade avariada do produto            OPERACIONAL                        —
PCHISTESTFILA                QTPENDENTE NUMBER(16,3)                                                                 Quantidade pendente do produto            OPERACIONAL                        —
PCHISTESTFILA                 DTGERACAO         DATE                                                              Data de inserção da PCHISTESTFILA            OPERACIONAL                        —
PCHISTESTFILA               TOTALVLICMS NUMBER(16,2)                                                              Total de ICMS contido no estoque.            OPERACIONAL                        —
PCHISTESTFILA                 TOTALVLST NUMBER(16,2)                                                                Total de ST contido no estoque.            OPERACIONAL                        —
PCHISTESTFILA                 DESCRICAO VARCHAR2(40)                                                                          Descrição do produto.            OPERACIONAL                        —
PCHISTESTFILA                    PERICM NUMBER(10,2)                                                                                % ICMS produto.            OPERACIONAL                        —
PCHISTESTFILA           ALIQICMSVIGENTE  NUMBER(5,2)                                                       Aliq. ICMS vigente para o produto na UF.            OPERACIONAL                        —
PCHISTESTFILA                   UNIDADE  VARCHAR2(2)                                                                  Unidade de medida do produto.            OPERACIONAL                        —
PCHISTESTFILA             TIPOMERCDEPTO  VARCHAR2(2)                                                    Tipo Merc. Do departamento do departamento.            OPERACIONAL                        —
PCHISTESTFILA                       NBM VARCHAR2(15)                                                                                NCM do produto.            OPERACIONAL                        —
PCHISTESTFILA                        DV  NUMBER(1,0)                                                       Digito verificador do código do produto.            OPERACIONAL                        —
PCHISTESTFILA                  TIPOMERC  VARCHAR2(2)                                                                         Tipo Merc. do produto.            OPERACIONAL                        —
PCHISTESTFILA           CODPRODSINTEGRA VARCHAR2(20)                                                      Cód.Prod. para envio no arquivo Sintegra.            OPERACIONAL                        —
PCHISTESTFILA                 IMPORTADO  VARCHAR2(1)                                                               Indica se o produto é Importado.            OPERACIONAL                        —
PCHISTESTFILA                 EMBALAGEM VARCHAR2(12)                                                                          Embalagem do produto.            OPERACIONAL                        —
PCHISTESTFILA           CLASSIFICFISCAL VARCHAR2(20)                                                               Classificação fiscal do produto.            OPERACIONAL                        —
PCHISTESTFILA               CODAUXILIAR VARCHAR2(20)                                                                       Cód.Auxiliar do produto.            OPERACIONAL                        —
PCHISTESTFILA            DTEXCLUSAOPROD         DATE                                                                   Data de exclusão do produto.            OPERACIONAL                        —
PCHISTESTFILA                 HISTORICO  VARCHAR2(1)                                                   Gerou histórico para o registro, sim ou não.            OPERACIONAL                        —
PCHISTESTFILA           PISCOFINSRETIDO  VARCHAR2(1)                                                               Indica se o PIS/COFINS é retido.            OPERACIONAL                        —
PCHISTESTFILA                    PERPIS NUMBER(12,4)                                                         Indica o percentual do PIS do produto.            OPERACIONAL                        —
PCHISTESTFILA                 PERCOFINS NUMBER(12,4)                                                         Indica o percentual COFINS do produto.            OPERACIONAL                        —
PCHISTESTFILA                    CODICM  NUMBER(8,4)                                                        Indica o percentual do ICMS do produto.            OPERACIONAL                        —
PCHISTESTFILA                 SITTRIBUT  VARCHAR2(3)                                                                  Indica a situação tributária.            OPERACIONAL                        —
PCHISTESTFILA                    PERCST NUMBER(12,4)                                                                     Indica o percentual de ST.            OPERACIONAL                        —
PCHISTESTFILA           CODGENEROFISCAL  NUMBER(6,0)                                                              Indica o código do genero fiscal.            OPERACIONAL                        —
PCHISTESTFILA               CUSTOFORNEC NUMBER(12,6)                                                                  Indica o custo do fornecedor.            OPERACIONAL                        —
PCHISTESTFILA              CODPRODRELEV NUMBER(10,0)                                                                   Código de Produto Relevante.            OPERACIONAL                        —
PCHISTESTFILA       CODSITTRIBPISCOFINS  NUMBER(3,0)                                                   Código da Situação tributária do PIS/COFINS.            OPERACIONAL                        —
PCHISTESTFILA                FUNDAPIANO  VARCHAR2(1) Produto pertencente ao FUNDAP, legislação do Espirito Santo, para impressão de livros fiscais.            OPERACIONAL                        —
PCHISTESTFILA                  QTULTENT NUMBER(16,3)                                                         Indica a quantidade da ultima entrada.            OPERACIONAL                        —
PCHISTESTFILA                QTTRANSITO NUMBER(22,8)                                                                         Quantidade em Trânsito            OPERACIONAL                        —
PCHISTESTFILA           TOTALVLBASEICMS NUMBER(16,2)                                                                    Valor Total da Base de ICMS            OPERACIONAL                        —
PCHISTESTFILA                TOTALVLIPI NUMBER(16,2)                                                                               Total Valor IPI.            OPERACIONAL                        —
PCHISTESTFILA                TOTALVLPIS NUMBER(16,2)                                                                               Total Valor PIS.            OPERACIONAL                        —
PCHISTESTFILA             TOTALVLCOFINS NUMBER(16,2)                                                                            Total Valor COFINS.            OPERACIONAL                        —
PCHISTESTFILA                CODINTERNO VARCHAR2(20)                                                           Código interno do produto da empresa            OPERACIONAL                        —
PCHISTESTFILA              QTFRENTELOJA NUMBER(22,6)                                                                  Quantidade no estoque da loja            OPERACIONAL                        —
PCHISTESTFILA             CUSTOFINSEMST NUMBER(18,6)                                                                        Custo financeiro sem ST            OPERACIONAL                        —
PCHISTESTFILA       CUSTOULTENTFINSEMST NUMBER(18,6)                                                      Custo financeiro sem ST da última entrada            OPERACIONAL                        —
PCHISTESTFILA          CUSTOULTENTSEMST NUMBER(18,6)                                                                 Custo sem ST da ultima entrada            OPERACIONAL                        —
PCHISTESTFILA          CUSTOFORNECSEMST NUMBER(18,6)                                                                           Custo fornece sem ST            OPERACIONAL                        —
PCHISTESTFILA    CUSTONFSEMSTGUIAULTENT NUMBER(18,6)                                                         Custo NF sem ST Guia da última entrada            OPERACIONAL                        —
PCHISTESTFILA              CUSTONFSEMST NUMBER(18,6)                                                                             Custo da NF sem ST            OPERACIONAL                        —
PCHISTESTFILA CUSTONFSEMSTGUIAULTENTTAB NUMBER(18,6)                                                     Custo NF sem ST Guia da última entrada TAB            OPERACIONAL                        —
PCHISTESTFILA           CUSTONFSEMSTTAB NUMBER(18,6)                                                                            Custo NF sem ST Tab            OPERACIONAL                        —
PCHISTESTFILA        CUSTOPROXIMACOMPRA NUMBER(18,6)                                                                           Custo próxima compra            OPERACIONAL                        —
PCHISTESTFILA   CUSTOPROXIMACOMPRASEMST NUMBER(18,6)                                                                    Custo próxima compra sem ST            OPERACIONAL                        —
PCHISTESTFILA              CUSTOREALLIQ NUMBER(18,6)                                                                             Custo real Líquido            OPERACIONAL                        —
PCHISTESTFILA            CUSTOULTENTANT NUMBER(18,6)                                                                  Custo última entrada anterior            OPERACIONAL                        —
PCHISTESTFILA           CUSTOULTENTCONT NUMBER(18,6)                                                               Custo contabil da última entrada            OPERACIONAL                        —
PCHISTESTFILA            CUSTOULTENTFIN NUMBER(18,6)                                                                Custo Financeiro última entrada            OPERACIONAL                        —
PCHISTESTFILA            CUSTOULTENTLIQ NUMBER(18,6)                                                                Custo Líquido da última entrada            OPERACIONAL                        —
PCHISTESTFILA                  DTULTENT         DATE                                                                            Data última entrada            OPERACIONAL                        —
PCHISTESTFILA             VLCUSTODIAFIN NUMBER(12,2)                                                                           Custo Financeiro dia            OPERACIONAL                        —
PCHISTESTFILA            VLCUSTODIAREAL NUMBER(12,2)                                                                              Custo Real do dia            OPERACIONAL                        —
PCHISTESTFILA             VLCUSTOMESFIN NUMBER(12,2)                                                                        Custo Financeiro do Mês            OPERACIONAL                        —
PCHISTESTFILA          VLCUSTOMESFINANT NUMBER(14,2)                                                               Custo Financeiro do Mês anterior            OPERACIONAL                        —
PCHISTESTFILA            VLCUSTOMESREAL NUMBER(12,2)                                                                              Custo Real do Mês            OPERACIONAL                        —
PCHISTESTFILA         VLCUSTOMESREALANT NUMBER(14,2)                                                                     Custo Real do Mês anterior            OPERACIONAL                        —
PCHISTESTFILA       VLFRETECONHECULTENT NUMBER(18,6)                                                     Valor conhecimento de frete última entrada            OPERACIONAL                        —
PCHISTESTFILA    VLFRETECONHECULTENTTAB NUMBER(18,6)                                              Valor conhecimento de frete última entrada Futuro            OPERACIONAL                        —
PCHISTESTFILA           VLIMPORTACAOFCI NUMBER(18,6)                                                                           Valor importação FCI            OPERACIONAL                        —
PCHISTESTFILA           VLPARCELAIMPFCI NUMBER(18,6)                                                                   Valor Parcela Importação FCI            OPERACIONAL                        —
PCHISTESTFILA            VLSTGUIAULTENT NUMBER(18,6)                                                             Valor do ST guia da última entrada            OPERACIONAL                        —
PCHISTESTFILA         VLSTGUIAULTENTTAB NUMBER(18,6)                                                         Valor Tab do ST guia da última entrada            OPERACIONAL                        —
PCHISTESTFILA                VLSTULTENT NUMBER(18,6)                                                                  Valor do ST da última entrada            OPERACIONAL                        —
PCHISTESTFILA             VLSTULTENTTAB NUMBER(18,6)                                                              Valor do ST da última entrada TAB            OPERACIONAL                        —
PCHISTESTFILA         VLULTENTCONTSEMST NUMBER(18,6)                                                        Valor contabil da última entrada sem ST            OPERACIONAL                        —
PCHISTESTFILA              VLULTPCOMPRA NUMBER(18,6)                                                               Valor do última pedido de compra            OPERACIONAL                        —
PCHISTESTFILA                   BASEBCR NUMBER(18,6)                                                                                 Valor base BCR            OPERACIONAL                        —
PCHISTESTFILA                     STBCR NUMBER(18,6)                                                                                      ST de BCR            OPERACIONAL                        —
PCHISTESTFILA               VLIPIULTENT NUMBER(18,6)                                                                 Valor de IPI da ultima entrada            OPERACIONAL                        —
PCHISTESTFILA             BASEIPIULTENT NUMBER(18,6)                                                                  Base de IPI da ultima entrada            OPERACIONAL                        —
PCHISTESTFILA             PERCIPIULTENT NUMBER(18,6)                                                            Percentual de IPI da ultima entrada            OPERACIONAL                        —
PCHISTESTFILA            QTTRANSITOTV13 NUMBER(22,8)                                                              Quantidade de estoque em trânsito            OPERACIONAL                        —
PCHISTESTFILA                   CODCEST  VARCHAR2(7)                                                                         Código CEST do produto            OPERACIONAL                        —
PCHISTESTFILA               QTINDUSTRIA NUMBER(22,8) Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação.            OPERACIONAL                        —
PCHISTESTFILA       QTESTOQUEEMTERCEIRO NUMBER(22,8)                                                            Quantidade de estoque em terceiros.            OPERACIONAL                        —
PCHISTESTFILA       QTESTOQUEDETERCEIRO NUMBER(22,8)                                                            Quantidade de estoque de terceiros.            OPERACIONAL                        —
PCHISTESTFILA            QTTRANSITOTV10 NUMBER(22,8)                         Quantidade em transito com o tipo de venda igual a 10 - Transferência.            OPERACIONAL                        —
PCHISTESTFILA               CUSTOFISCAL NUMBER(18,6)                                                                             Custo Medio Fiscal            OPERACIONAL                        —
PCHISTESTFILA         CUSTOULTENTFISCAL NUMBER(18,6)                                                                    Custo fiscal ultima entrada            OPERACIONAL                        —
PCHISTESTFILA         QTTRANSITOBENEFIC NUMBER(22,8)                               Quantidade de estoque em trânsito específica para beneficiamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*