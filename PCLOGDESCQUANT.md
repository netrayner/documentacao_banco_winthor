# 📊 Tabela: PCLOGDESCQUANT

### Estrutura de Colunas e Restrições

        Tabela                 Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGDESCQUANT                CODPROD  NUMBER(6,0)                                                                             Código do Produto.            OPERACIONAL                        —
PCLOGDESCQUANT        INICIOINTERVALO NUMBER(10,4)                                                  Quantidade inicial do item que terá desconto.            OPERACIONAL                        —
PCLOGDESCQUANT           FIMINTERVALO NUMBER(10,4)                                                    Quantidade final do item que terá desconto.            OPERACIONAL                        —
PCLOGDESCQUANT               PERCDESC  NUMBER(6,2)                                                                        Percentual de desconto.            OPERACIONAL                        —
PCLOGDESCQUANT              NUMREGIAO  NUMBER(4,0)                                                   Código da Região que prevalecerá o desconto.            OPERACIONAL                        —
PCLOGDESCQUANT               DTINICIO         DATE                                    Data Início do período de vigência da política de desconto.            OPERACIONAL                        —
PCLOGDESCQUANT                  DTFIM         DATE                                       Data Fim do período de vigência da política de desconto.            OPERACIONAL                        —
PCLOGDESCQUANT               CODPRACA  NUMBER(4,0)                                                    Código da Praça que prevalecerá o desconto.            OPERACIONAL                        —
PCLOGDESCQUANT            PERCDESCVRJ  NUMBER(6,2)                                                                 Percentual de desconto Varejo.            OPERACIONAL                        —
PCLOGDESCQUANT             PERCDESCVP NUMBER(10,4)                                                          Percentual de desconto Venda a Prazo.            OPERACIONAL                        —
PCLOGDESCQUANT          PERCDESCFINVV NUMBER(10,4)                                               Percentual de desconto financeiro venda a vista.            OPERACIONAL                        —
PCLOGDESCQUANT          PERCDESCFINVP NUMBER(10,4)                                               Percentual de desconto financeiro venda a Prazo.            OPERACIONAL                        —
PCLOGDESCQUANT           TIPODESCONTO  VARCHAR2(1)                                                                              Tipo do desconto.            OPERACIONAL                        —
PCLOGDESCQUANT             PERDESCMAX NUMBER(10,2)                                                                 Percentual máximo de desconto.            OPERACIONAL                        —
PCLOGDESCQUANT            CODPLPAGMAX  NUMBER(4,0)                                   Indica o Plano de Pagamento máximo para desconto por volume.            OPERACIONAL                        —
PCLOGDESCQUANT    CREDITASOBREPTABELA  VARCHAR2(1) Indica se Credita RCA na venda com preço maior que o preço com desconto por volume automático.            OPERACIONAL                        —
PCLOGDESCQUANT                   DATA         DATE                                            Data de Exclusão do registro da tabela PCDESCQUANT.            OPERACIONAL                        —
PCLOGDESCQUANT            CODDESCONTO  NUMBER(8,0)                                                                   Indica o código do desconto.            OPERACIONAL                        —
PCLOGDESCQUANT CONSIDERACALCGIROMEDIC  VARCHAR2(1)                                           Considera politica no calculo do giro (medicamentos)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*