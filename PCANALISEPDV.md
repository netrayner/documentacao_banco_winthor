# 📊 Tabela: PCANALISEPDV

### Estrutura de Colunas e Restrições

      Tabela                  Coluna Tipo/Tamanho                                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCANALISEPDV                  NUMSEQ NUMBER(10,0)                                                                         NÚMERO DE SEQUÊNCIA.    CHAVE PRIMÁRIA (PK)                        —
PCANALISEPDV                    DATA         DATE                                                                            DATA DE GRAVACAO.    CHAVE PRIMÁRIA (PK)                        —
PCANALISEPDV               CODFILIAL  VARCHAR2(2)                                                                               CÓDIGO FILIAL.    CHAVE PRIMÁRIA (PK)                        —
PCANALISEPDV                NUMCAIXA  NUMBER(4,0)                                                                             NÚMERO DO CAIXA.    CHAVE PRIMÁRIA (PK)                        —
PCANALISEPDV            CODFUNCCAIXA  NUMBER(8,0)                                                                      CÓDIGO DO FUNCIONÁRIO .    CHAVE PRIMÁRIA (PK)                        —
PCANALISEPDV           CODFUNCSUPERV  NUMBER(8,0)                                                                        CÓDIGO DO SUPERVISOR.            OPERACIONAL                        —
PCANALISEPDV           NUMSEQENTRADA NUMBER(10,0)                                                                 NÚMERO DE SEQUÊNCIA ENTRADA.            OPERACIONAL                        —
PCANALISEPDV          GTVENDAINICIAL NUMBER(16,2)                                                                         GT INICIAL DA VENDA.            OPERACIONAL                        —
PCANALISEPDV            GTVENDAFINAL NUMBER(16,2)                                                                           GT FINAL DA VENDA.            OPERACIONAL                        —
PCANALISEPDV         GTCANCELINICIAL NUMBER(16,2)                                                                  GT INICIAL DO CANCELAMENTO.            OPERACIONAL                        —
PCANALISEPDV           GTCANCELFINAL NUMBER(16,2)                                                                    GT FINAL DO CANCELAMENTO.            OPERACIONAL                        —
PCANALISEPDV           GTDESCINICIAL NUMBER(16,2)                                                                      GT INICIAL DO DESCONTO.            OPERACIONAL                        —
PCANALISEPDV             GTDESCFINAL NUMBER(16,2)                                                                        GT FINAL DO DESCONTO.            OPERACIONAL                        —
PCANALISEPDV             DTHRENTRADA         DATE                                                                      DATA E HORA DA ENTRADA.            OPERACIONAL                        —
PCANALISEPDV               DTHRSAIDA         DATE                                                                        DATA E HORA DA SAÍDA.            OPERACIONAL                        —
PCANALISEPDV          QTDETEMPOPAUSA NUMBER(10,0)                                                                   QTDE DE PAUSA DO OPERADOR.            OPERACIONAL                        —
PCANALISEPDV      QTDETEMPOVENDAITEM NUMBER(10,0)                                                                    QTDE DE TEMPO VENDA ITEM.            OPERACIONAL                        —
PCANALISEPDV     QTDETEMPOTOTALVENDA NUMBER(10,0)                                                                QTDE DE TEMPO TOTAL DE VENDA.            OPERACIONAL                        —
PCANALISEPDV            QTDECLIENTES NUMBER(10,0)                                                                            QTDE DE CLIENTES.            OPERACIONAL                        —
PCANALISEPDV           QTDEITEMVENDA NUMBER(13,3)                                                                       QTDE DE ITEM NA VENDA.            OPERACIONAL                        —
PCANALISEPDV  QTDEITEMVENDADIFERENCA NUMBER(13,3)                                                        QTDE DE DIFERENÇA NOS ITENS DA VENDA.            OPERACIONAL                        —
PCANALISEPDV              VALORVENDA NUMBER(13,2)                                                                              VALOR DA VENDA.            OPERACIONAL                        —
PCANALISEPDV     VALORVENDADIFERENCA NUMBER(13,2)                                                                 VALOR DE DIFERENCA NA VENDA.            OPERACIONAL                        —
PCANALISEPDV   VALORFINALIZDIFERENCA NUMBER(13,2)                                                          VALOR DE DIFERENCA NA FINALIZADORA.            OPERACIONAL                        —
PCANALISEPDV          QTDEITEMCANCEL NUMBER(13,3)                                                                      QTDE DE ITEM CANCELADO.            OPERACIONAL                        —
PCANALISEPDV             VALORCANCEL NUMBER(16,3)                                                                       VALOR DO CANCELAMENTO.            OPERACIONAL                        —
PCANALISEPDV               VALORDESC NUMBER(13,2)                                                                           VALOR DE DESCONTO.            OPERACIONAL                        —
PCANALISEPDV            VALORENCARGO NUMBER(13,2)                                                                            VALOR DE ENCARGO.            OPERACIONAL                        —
PCANALISEPDV             QTDESANGRIA  NUMBER(5,0)                                                                             QTDE DA SANGRIA.            OPERACIONAL                        —
PCANALISEPDV            VALORSANGRIA NUMBER(13,2)                                                                            VALOR DA SANGRIA.            OPERACIONAL                        —
PCANALISEPDV        VALORSANGRIAAUTO NUMBER(13,2)                                                                    VALOR SANGRIA AUTOMATICO.            OPERACIONAL                        —
PCANALISEPDV   VALORSANGRIADIFERENCA NUMBER(13,2)                                                                  VALOR DIFERENCA NA SANGRIA.            OPERACIONAL                        —
PCANALISEPDV  QTDESANGRIARECEBTOBANC NUMBER(10,0)                                                           QTDE SANGRIA RECEBIMENTO BANCARIO.            OPERACIONAL                        —
PCANALISEPDV VALORSANGRIARECEBTOBANC NUMBER(13,2)                                                          VALOR SANGRIA RECEBIMENTO BANCARIO.            OPERACIONAL                        —
PCANALISEPDV   VALORENTRADANUMERARIO NUMBER(13,2)                                                                  VALOR DE RETIRADA DO CAIXA.            OPERACIONAL                        —
PCANALISEPDV         QTDELINHASCUPOM NUMBER(10,0)                                                                      QTDE DE LINHA NO CUPOM.            OPERACIONAL                        —
PCANALISEPDV     QTDEVOLUMESPRODUTOS NUMBER(10,0)                                                                 QTDE DE VOLUMES DE PRODUTOS.            OPERACIONAL                        —
PCANALISEPDV      QTDEABERTURAGAVETA  NUMBER(5,0)                                                              QTDE VEZES QUE ABRIU A GAVETA .            OPERACIONAL                        —
PCANALISEPDV        QTDECUPONSCANCEL NUMBER(10,0)                                                                   QTDE DE CUPONS CANCELADOS.            OPERACIONAL                        —
PCANALISEPDV         VALORFUNDOTROCO NUMBER(13,2)                                                                     VALOR DE FUNDO DE CAIXA.            OPERACIONAL                        —
PCANALISEPDV    QTDETEMPOCAIXAABERTO NUMBER(10,0)                                                      Tempo total em que o caixa ficou aberto            OPERACIONAL                        —
PCANALISEPDV        QTDETEMPOINATIVO NUMBER(10,0)                                                     Tempo total em que o caixa ficou inativo            OPERACIONAL                        —
PCANALISEPDV          QTDESUPRIMENTO  NUMBER(5,0)                Quantidade de suprimentos realizados durante o tempo que o caixa ficou aberto            OPERACIONAL                        —
PCANALISEPDV         VALORSUPRIMENTO NUMBER(13,2) Valor total dos suprimentos que foram realizados durante o tempo em que o caixa ficou aberto            OPERACIONAL                        —
PCANALISEPDV               HRINICIAL  VARCHAR2(8)                                                                         Hora inicial análise            OPERACIONAL                        —
PCANALISEPDV                 HRFINAL  VARCHAR2(8)                                                                           Hora final análise            OPERACIONAL                        —
PCANALISEPDV               EXPORTADO  VARCHAR2(1)                                                       Identifica se o registro foi exportado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*