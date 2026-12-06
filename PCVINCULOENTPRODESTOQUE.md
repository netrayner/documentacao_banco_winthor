# 📊 Tabela: PCVINCULOENTPRODESTOQUE

### Estrutura de Colunas e Restrições

                 Tabela               Coluna Tipo/Tamanho                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVINCULOENTPRODESTOQUE        CODSEQVINCULO NUMBER(18,0)                                                                    Sequência de cadastro            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            CODFILIAL  VARCHAR2(2)                                                             Código da Filial da Operação            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE              CODPROD  NUMBER(6,0)                                                                        Código do Produto            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE          NUMTRANSENT NUMBER(10,0)                                                   Número da transaçaõ da nota de entrada            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE              NUMNOTA NUMBER(10,0)                                                                Número da nota de entrada            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE         DTINVENTARIO         DATE                                                            Data do inventário processado            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            CODFORNEC  NUMBER(6,0)                                                                     Código do Fornecedor            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE DESCRICAO_FORNECEDOR VARCHAR2(60)                                                                  Descrição do fornecedor            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE         UFFORNECEDOR  VARCHAR2(2)                                                                         UF do Fornecedor            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            DTENTRADA         DATE                                                                          Data da entrada            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE                 CFOP  NUMBER(4,0)                                                                                     Cfop            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE              CSTICMS  NUMBER(3,0)                                                                                      CST            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE                   QT NUMBER(22,8)                                                  Quantidade utilizada da nota de entrada            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE           VLBASEICMS NUMBER(18,6)                                                                    Valor da base de icms            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE               VLICMS NUMBER(18,6)                                                                            Valor do icms            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE             VLBASEST NUMBER(18,6)                                                                 Valor da base do icms ST            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE                 VLST NUMBER(18,6)                                                                         Valor do icms ST            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE        VLBASEICMSBCR NUMBER(18,6)                                                                Valor da base do icms BCR            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            VLICMSBCR NUMBER(18,6)                                                                        Valor do icms BCR            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE       VLBASESTFORANF NUMBER(18,6)                                                                 Valor da base ST fora NF            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE           VLSTFORANF NUMBER(18,6)                                                                      Valor da ST fora NF            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE          VLBASESTBCR NUMBER(18,6)                                                                     Valor da base ST BCR            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            VLSTSTBCR NUMBER(18,6)                                                                          Valor da ST BCR            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE      VLBASEPISCOFINS NUMBER(20,6)                                                   Valor da base de cálculo do Pis/Cofins            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE                VLPIS NUMBER(18,6)                                                                             Valor do Pis            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE             VLCOFINS NUMBER(24,6)                                                                          Valor do Cofins            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            VLBASEIPI NUMBER(18,6)                                                          Valor da base de cálculo do IPI            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE                VLIPI NUMBER(18,6)                                                                             Valor do IPI            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE               VLFECP NUMBER(18,6)                                                                            Valor do FECP            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE         VLFECPSTGUIA NUMBER(18,6)                                                                 Valor do FECP de ST Guia            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE           VLFCPSTRET NUMBER(18,6)                                                                  Valor do FECP ST Retido            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE            PUNITCONT NUMBER(18,6)                                                        Valor unitário do item de entrada            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE         ORIGMERCTRIB  VARCHAR2(1)                                                                     Origem da Mercadoria            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE             CST_H020  VARCHAR2(3)                                                               Cst informado na tela 1074            OPERACIONAL                        —
PCVINCULOENTPRODESTOQUE      VLICMSRESTITUIR NUMBER(18,6) Valor ICMS a restituir (Base ST pela Alíquota interna do cadastro de produto por filial)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*