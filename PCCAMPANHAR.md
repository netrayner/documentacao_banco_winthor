# 📊 Tabela: PCCAMPANHAR

### Estrutura de Colunas e Restrições

     Tabela             Coluna Tipo/Tamanho                                                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAMPANHAR        CODCAMPANHA NUMBER(10,0)                                                                      Indica o código da campanha.    CHAVE PRIMÁRIA (PK)                        —
PCCAMPANHAR            CODUSUR  NUMBER(4,0)                                                               Indica o código do RCA da campanha.    CHAVE PRIMÁRIA (PK)                        —
PCCAMPANHAR          CODSUPERV  NUMBER(4,0)                                                 Indica o código do Supervisor do RCA da campanha.            OPERACIONAL                        —
PCCAMPANHAR           METAQTDE  NUMBER(6,0)                                                              Indica a meta em quantidade por RCA.            OPERACIONAL                        —
PCCAMPANHAR          METAVALOR NUMBER(18,6)                                                                   Indica a meta em valor por RCA.            OPERACIONAL                        —
PCCAMPANHAR      METAQTPOSITIV  NUMBER(6,0)                                      Indica a meta em quantidade de clientes positivados por RCA.            OPERACIONAL                        —
PCCAMPANHAR    METAPERCPOSITIV  NUMBER(6,2)                                      Indica a meta em percentual de clientes positivados por RCA.            OPERACIONAL                        —
PCCAMPANHAR QTMIXMINIMOPOSITIV  NUMBER(6,0)                 Indica a quantidade do mix mínimo a ser vendido para considerar como positivação.            OPERACIONAL                        —
PCCAMPANHAR        QTCLIATIVOS  NUMBER(6,0)                         Indica a quantidade de clientes ativos por RCA no fechamento da campanha.            OPERACIONAL                        —
PCCAMPANHAR   QTCLIPOSITIVADOS  NUMBER(6,0)                    Indica a quantidade de clientes positivados por RCA no fechamento da campanha.            OPERACIONAL                        —
PCCAMPANHAR     QTVENDAPRODRCA NUMBER(14,4) Indica a quantidade total vendida de cada produto da campanha pelo RCA no fechamento da campanha.            OPERACIONAL                        —
PCCAMPANHAR     VLVENDAPRODRCA NUMBER(18,6)      Indica o valor total vendido de cada produto da campanha pelo RCA no fechamento da campanha.            OPERACIONAL                        —
PCCAMPANHAR        VLPREMIACAO NUMBER(18,6)                          Indica o valor total da premiação paga ao RCA no fechamento da campanha.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*