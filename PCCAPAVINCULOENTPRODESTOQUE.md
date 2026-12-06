# 📊 Tabela: PCCAPAVINCULOENTPRODESTOQUE

### Estrutura de Colunas e Restrições

                     Tabela               Coluna Tipo/Tamanho                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAPAVINCULOENTPRODESTOQUE        CODSEQVINCULO NUMBER(18,0)                                                                    Sequência de cadastro    CHAVE PRIMÁRIA (PK)                        —
PCCAPAVINCULOENTPRODESTOQUE            CODFILIAL  VARCHAR2(2)                                                             Código da Filial da Operação            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE              CODPROD  NUMBER(6,0)                                                                        Código do Produto            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE         DTINVENTARIO         DATE                                                                       Data do inventário            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE                QTEST NUMBER(22,8)                    Quantidade de produtos em estoque com base na informação da pchistest            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE       QTTRANSITOTV13 NUMBER(22,8)                                                  Quantidade de produtos em transito TV13            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE            SITTRIBUT  VARCHAR2(3)                                                            Código da Situação Tributária            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE              UNIDADE  VARCHAR2(2)                                                                                  Unidade            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE           CODINTERNO VARCHAR2(20)                                                                Código Interno do produto            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE            DESCRICAO VARCHAR2(40)                                                                     Descrição do produto            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE                  NCM VARCHAR2(15)                                                                            Código do NCM            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE      VLTOTALBASEICMS NUMBER(18,6)                                         Soma da base de cálculo de icms normal das notas            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE          VLTOTALICMS NUMBER(18,6)                                                            Soma do icms normal das notas            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE        VLTOTALBASEST NUMBER(18,6)                                                       Soma da base de cálculo de icms ST            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE            VLTOTALST NUMBER(18,6)                                                                          Soma do icms ST            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE   VLTOTALBASEICMSBCR NUMBER(18,6)                                                      Soma da base de cálculo de icms BCR            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE       VLTOTALICMSBCR NUMBER(18,6)                                                                         Soma so icms BCR            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE  VLTOTALBASESTFORANF NUMBER(18,6)                                               Soma da Base de cálculo do ST fora da Nota            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE      VLTOTALSTFORANF NUMBER(18,6)                                                                  Soma do ST fora da Nota            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE     VLTOTALBASESTBCR NUMBER(18,6)                                                                   Soma da Base do ST BCR            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE       VLTOTALSTSTBCR NUMBER(18,6)                                                                           Soma do ST BCR            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE      VLMEDIABASEICMS NUMBER(18,6)                                                              Valor médio da Base de icms            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE          VLMEDIAICMS NUMBER(18,6)                                                                      Valor médio do icms            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE        VLMEDIABASEST NUMBER(18,6)                                                                   Valor médio da Base ST            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE            VLMEDIAST NUMBER(18,6)                                                                        Valor médio da ST            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE          VLCUSTOCONT NUMBER(18,6)                                                                    Custo Contábio do Dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE           VLCUSTOFIN NUMBER(18,6)                                                                  Custo Financeiro do dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE          VLCUSTOREAL NUMBER(18,6)                                                                        Custo Real do dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE     VLCUSTOREALSEMST NUMBER(18,6)                                                                 Custo Real sem ST do dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE           VLCUSTOREP NUMBER(18,6)                                                                         Custo Rep do dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE        VLCUSTOULTENT NUMBER(18,6)                                                              Custo última entrada do dia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE             VLULTENT NUMBER(18,6)                                                                     Valor última entrada            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE    VLULTENTCONTSEMST NUMBER(18,6)                                                              Valor última entrada sem ST            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE      VLBASEPISCOFINS NUMBER(20,6)                                                   Valor da base de cálculo do Pis/Cofins            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE                VLPIS NUMBER(18,6)                                                                             Valor do Pis            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE             VLCOFINS NUMBER(24,6)                                                                          Valor do Cofins            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE            VLBASEIPI NUMBER(18,6)                                                          Valor da base de cálculo do IPI            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE                VLIPI NUMBER(18,6)                                                                             Valor do IPI            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE               VLFECP NUMBER(18,6)                                                                            Valor do FECP            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE         VLFECPSTGUIA NUMBER(18,6)                                                                 Valor do FECP de ST Guia            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE           VLFCPSTRET NUMBER(18,6)                                                                  Valor do FECP ST Retido            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE           VLMEDIAFCP NUMBER(18,6)                                                                       Valor média do FCP            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE VLTOTALICMSRESTITUIR NUMBER(18,6) Total ICMS a restituir (Base ST pela Alíquota interna do cadastro de produto por filial)            OPERACIONAL                        —
PCCAPAVINCULOENTPRODESTOQUE         VLMEDIAPUNIT NUMBER(18,6)                                                                     Valor médio do punit            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*