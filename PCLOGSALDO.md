# 📊 Tabela: PCLOGSALDO

### Estrutura de Colunas e Restrições

    Tabela                        Coluna  Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGSALDO                      CODSALDO  NUMBER(20,0)                                     Chave tabela    CHAVE PRIMÁRIA (PK)                        —
PCLOGSALDO                     CODFILIAL   VARCHAR2(2)                                    Código filial            OPERACIONAL                        —
PCLOGSALDO                 CODPLANOCONTA   NUMBER(5,0)                               Código plano conta            OPERACIONAL                        —
PCLOGSALDO                           MES   NUMBER(2,0)                                              Mês            OPERACIONAL                        —
PCLOGSALDO                           ANO   NUMBER(4,0)                                              Ano            OPERACIONAL                        —
PCLOGSALDO                CODREDUZIDO_PC  VARCHAR2(12)                         Código reduzido da conta            OPERACIONAL                        —
PCLOGSALDO                   VALORDEBITO  NUMBER(22,2)                                     Valor debito            OPERACIONAL                        —
PCLOGSALDO                  VALORCREDITO  NUMBER(22,2)                                    Valor crédito            OPERACIONAL                        —
PCLOGSALDO            VLRDEBENCERRAMENTO  NUMBER(22,2)                        Valor debito encerramento            OPERACIONAL                        —
PCLOGSALDO            VLRCREENCERRAMENTO  NUMBER(22,2)                       Valor crédito encerramento            OPERACIONAL                        —
PCLOGSALDO                LOTEIMPORTACAO  NUMBER(10,0)                                  Lote importação            OPERACIONAL                        —
PCLOGSALDO                  VLRDEBCONCIL  NUMBER(22,2)                         Valor debito conciliação            OPERACIONAL                        —
PCLOGSALDO                  VLRCRECONCIL  NUMBER(22,2)                        Valor credito conciliação            OPERACIONAL                        —
PCLOGSALDO      VLRDEBCONCILENCERRAMENTO  NUMBER(22,2)            Valor debito conciliação encerramento            OPERACIONAL                        —
PCLOGSALDO      VLRCRECONCILENCERRAMENTO  NUMBER(22,2)           Valor credito conciliação encerramento            OPERACIONAL                        —
PCLOGSALDO              CODCONFEXERCICIO   NUMBER(8,0)                    Código configuração exercício            OPERACIONAL                        —
PCLOGSALDO                      PROGRAMA VARCHAR2(100)                               Programa alteração            OPERACIONAL                        —
PCLOGSALDO                   EQUIPAMENTO VARCHAR2(100)                            Equipamento alteração            OPERACIONAL                        —
PCLOGSALDO                       USUARIO VARCHAR2(100)                                Usuario alteração            OPERACIONAL                        —
PCLOGSALDO                       DATALOG          DATE                                   Data alteração            OPERACIONAL                        —
PCLOGSALDO                 TIPO_OPERACAO   VARCHAR2(5)                                    Tipo operação            OPERACIONAL                        —
PCLOGSALDO                USUARIOWINTHOR VARCHAR2(100)                        Usuario alteração Winthor            OPERACIONAL                        —
PCLOGSALDO                CODFILIAL_NOVO   VARCHAR2(2)                            Novo código de filial            OPERACIONAL                        —
PCLOGSALDO            CODPLANOCONTA_NOVO   NUMBER(5,0)                              Novo plano de conta            OPERACIONAL                        —
PCLOGSALDO                      MES_NOVO   NUMBER(2,0)                                         Novo mês            OPERACIONAL                        —
PCLOGSALDO                      ANO_NOVO   NUMBER(4,0)                                         Novo ano            OPERACIONAL                        —
PCLOGSALDO           CODREDUZIDO_PC_NOVO  VARCHAR2(12)                             Novo código reduzido            OPERACIONAL                        —
PCLOGSALDO              VALORDEBITO_NOVO  NUMBER(22,2)                             Novo valor de débito            OPERACIONAL                        —
PCLOGSALDO             VALORCREDITO_NOVO  NUMBER(22,2)                            Novo valor de credito            OPERACIONAL                        —
PCLOGSALDO       VLRDEBENCERRAMENTO_NOVO  NUMBER(22,2)             Novo valor de débito do encerramento            OPERACIONAL                        —
PCLOGSALDO       VLRCREENCERRAMENTO_NOVO  NUMBER(22,2)            Novo valor de credito do encerramento            OPERACIONAL                        —
PCLOGSALDO           LOTEIMPORTACAO_NOVO  NUMBER(10,0)                          Novo lote de importação            OPERACIONAL                        —
PCLOGSALDO             VLRDEBCONCIL_NOVO  NUMBER(22,2)                  Novo valor de débito conciliado            OPERACIONAL                        —
PCLOGSALDO             VLRCRECONCIL_NOVO  NUMBER(22,2)                 Novo valor de credito conciliado            OPERACIONAL                        —
PCLOGSALDO VLRDEBCONCILENCERRAMENTO_NOVO  NUMBER(22,2) Novo valor de débito conciliado do encerramento.            OPERACIONAL                        —
PCLOGSALDO VLRCRECONCILENCERRAMENTO_NOVO  NUMBER(22,2) Novo valor de crédito conciliado do encerramento            OPERACIONAL                        —
PCLOGSALDO         CODCONFEXERCICIO_NOVO   NUMBER(8,0)          Novo código de conferência do exercício            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*