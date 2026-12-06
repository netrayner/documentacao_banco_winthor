# 📊 Tabela: PCFILASALDOCNB

### Estrutura de Colunas e Restrições

        Tabela                   Coluna  Tipo/Tamanho                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILASALDOCNB                   CODIGO  NUMBER(20,0)                                                    Chave tabela    CHAVE PRIMÁRIA (PK)                        —
PCFILASALDOCNB                CODFILIAL   VARCHAR2(2)                                                   Código filial            OPERACIONAL                        —
PCFILASALDOCNB            CODPLANOCONTA   NUMBER(5,0)                                           Código plano de conta            OPERACIONAL                        —
PCFILASALDOCNB                      MES   NUMBER(2,0)                                                    Mês do saldo            OPERACIONAL                        —
PCFILASALDOCNB                      ANO   NUMBER(4,0)                                                    Ano do saldo            OPERACIONAL                        —
PCFILASALDOCNB           CODREDUZIDO_PC  VARCHAR2(12)                                        Código reduzido da conta            OPERACIONAL                        —
PCFILASALDOCNB              CODCONTA_PC  VARCHAR2(40)                                       Código análitico da conta            OPERACIONAL                        —
PCFILASALDOCNB              VALORDEBITO  NUMBER(22,2)                                                    Valor debito            OPERACIONAL                        —
PCFILASALDOCNB             VALORCREDITO  NUMBER(22,2)                                                   Valor credito            OPERACIONAL                        —
PCFILASALDOCNB       VLRDEBENCERRAMENTO  NUMBER(22,2)                                    Valor debito de encerramento            OPERACIONAL                        —
PCFILASALDOCNB       VLRCREENCERRAMENTO  NUMBER(22,2)                                   Valor credito de encerramento            OPERACIONAL                        —
PCFILASALDOCNB             VLRDEBCONCIL  NUMBER(22,2)                                         Valor debito conciliado            OPERACIONAL                        —
PCFILASALDOCNB             VLRCRECONCIL  NUMBER(22,2)                                        Valor credito conciliado            OPERACIONAL                        —
PCFILASALDOCNB VLRDEBCONCILENCERRAMENTO  NUMBER(22,2)                         Valor debito conciliado de encerramento            OPERACIONAL                        —
PCFILASALDOCNB VLRCRECONCILENCERRAMENTO  NUMBER(22,2)                        Valor credito conciliado de encerramento            OPERACIONAL                        —
PCFILASALDOCNB              EQUIPAMENTO VARCHAR2(100)                                            Equipamento inclusão            OPERACIONAL                        —
PCFILASALDOCNB                   ROTINA VARCHAR2(100)                                                 Rotina inclusão            OPERACIONAL                        —
PCFILASALDOCNB                  USUARIO VARCHAR2(100)                                                Usuario inclusão            OPERACIONAL                        —
PCFILASALDOCNB                 DATAHORA          DATE                                              Data hora inclusão            OPERACIONAL                        —
PCFILASALDOCNB              CODPARCEIRO  NUMBER(10,0)                                             Código do parceiro             OPERACIONAL                        —
PCFILASALDOCNB             TIPOPARCEIRO   VARCHAR2(1) Define o tipo do parceiro, se é: fornecedor, RCA, cliente e etc            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*