# 📊 Tabela: PCLOGATUALIZAINVENT

### Estrutura de Colunas e Restrições

             Tabela         Coluna Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGATUALIZAINVENT      CODFILIAL  VARCHAR2(2)                       Código da filial do inventário            OPERACIONAL                        —
PCLOGATUALIZAINVENT           DATA         DATE                    Data de atualização do inventário            OPERACIONAL                        —
PCLOGATUALIZAINVENT      NUMINVENT  NUMBER(8,0)                      Número do inventário atualizado            OPERACIONAL                        —
PCLOGATUALIZAINVENT        CODPROD  NUMBER(6,0)                      Código do produto do inventário            OPERACIONAL                        —
PCLOGATUALIZAINVENT        NUMLOTE VARCHAR2(15)                            Número do lote do produto            OPERACIONAL                        —
PCLOGATUALIZAINVENT       QTINVENT NUMBER(22,8)                                Quantidade atualizada            OPERACIONAL                        —
PCLOGATUALIZAINVENT       QTESTGER NUMBER(22,8)                                        Estoque atual            OPERACIONAL                        —
PCLOGATUALIZAINVENT        PERCDIF NUMBER(22,8) Percentual de diferença entre o estoque e a contagem            OPERACIONAL                        —
PCLOGATUALIZAINVENT CUSTOUTILIZADO VARCHAR2(50)                      O custo utilizado no inventário            OPERACIONAL                        —
PCLOGATUALIZAINVENT        VLCUSTO NUMBER(22,8)                             Valor do custo utilizado            OPERACIONAL                        —
PCLOGATUALIZAINVENT          QTDIF NUMBER(22,8)                              Quantidade de diferença            OPERACIONAL                        —
PCLOGATUALIZAINVENT          VLDIF NUMBER(22,8)                                   Valor da diferança            OPERACIONAL                        —
PCLOGATUALIZAINVENT     TIPOAJUSTE  VARCHAR2(2)                                                  Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*