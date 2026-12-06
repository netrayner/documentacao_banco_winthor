# 📊 Tabela: PCRAZAOFORNEC

### Estrutura de Colunas e Restrições

       Tabela        Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRAZAOFORNEC        NUMSEQ NUMBER(12,0)                                       Indica o número de sequência.    CHAVE PRIMÁRIA (PK)                        —
PCRAZAOFORNEC     CODFORNEC  NUMBER(6,0)                                      Indica o código do fornecedor.            OPERACIONAL                        —
PCRAZAOFORNEC          DATA         DATE                                        Indica a data do lançamento.            OPERACIONAL                        —
PCRAZAOFORNEC     HISTORICO VARCHAR2(60)                                   Indica o historico do lançamento.            OPERACIONAL                        —
PCRAZAOFORNEC       NUMNOTA NUMBER(10,0)                                             Indica o número de nota            OPERACIONAL                        —
PCRAZAOFORNEC   NUMTRANSENT NUMBER(12,0)                                       Indica o número da transação.            OPERACIONAL                        —
PCRAZAOFORNEC         DUPLI  VARCHAR2(2)                               Indica o número da duplicata/percela.            OPERACIONAL                        —
PCRAZAOFORNEC         VALOR NUMBER(18,2)                                       Indica o valor do lançamento.            OPERACIONAL                        —
PCRAZAOFORNEC      VLDEBITO NUMBER(18,2)                                           Indica o valor do débito.            OPERACIONAL                        —
PCRAZAOFORNEC     VLCREDITO NUMBER(18,2)                                          Indica o valor do crédito.            OPERACIONAL                        —
PCRAZAOFORNEC          TIPO  VARCHAR2(3)                                        Indica o tipo de lançamento.            OPERACIONAL                        —
PCRAZAOFORNEC        RECNUM  NUMBER(8,0)                                      Numero de lançamento do título            OPERACIONAL                        —
PCRAZAOFORNEC FORMAAPURACAO  VARCHAR2(1) Forma de apuração dos lançamentos (P - Pagamento / C - Compensação)            OPERACIONAL                        —
PCRAZAOFORNEC   DATAGERACAO         DATE                  Data em que os lançamentos foram gerados na tabela            OPERACIONAL                        —
PCRAZAOFORNEC     CODFILIAL  VARCHAR2(2)                                          Indica o código da filial.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*