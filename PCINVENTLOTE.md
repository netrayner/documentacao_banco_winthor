# 📊 Tabela: PCINVENTLOTE

### Estrutura de Colunas e Restrições

      Tabela               Coluna Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINVENTLOTE            NUMINVENT  NUMBER(8,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTLOTE                 DATA         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE            CODFILIAL  VARCHAR2(2)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTLOTE              CODPROD  NUMBER(6,0)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTLOTE                  QT1 NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE                  QT2 NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE                  QT3 NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE              NUMLOTE VARCHAR2(15)                                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINVENTLOTE             QTESTGER NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE               QTLOTE NUMBER(20,8)                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE            DATACONT1         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE            DATACONT2         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE            DATACONT3         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE         DTATUALIZADO         DATE                                                         Sem descrição            OPERACIONAL                        —
PCINVENTLOTE         QTATUALIZADA NUMBER(22,2)          Indica o estoque que foi atualizado no inventário.            OPERACIONAL                        —
PCINVENTLOTE               DTVAL1         DATE                                          Data de Validade 1            OPERACIONAL                        —
PCINVENTLOTE               DTVAL2         DATE                                          Data de Validade 2            OPERACIONAL                        —
PCINVENTLOTE               DTVAL3         DATE                                          Data de Validade 3            OPERACIONAL                        —
PCINVENTLOTE           DTVALIDADE         DATE                                 Campo para data de validade            OPERACIONAL                        —
PCINVENTLOTE                QTEST NUMBER(22,8)                                 Estoque Contábil do produto            OPERACIONAL                        —
PCINVENTLOTE QTUTILIZAATUALIZACAO NUMBER(22,8)             Quantidade utilizada na atualização do estoque.            OPERACIONAL                        —
PCINVENTLOTE                CUSTO NUMBER(18,6)                               Custo do produto no invetário            OPERACIONAL                        —
PCINVENTLOTE             CODLOCAL VARCHAR2(20)                               Código do local do inventário CHAVE ESTRANGEIRA (FK)          PCLOCALINVENTARIO
PCINVENTLOTE       GERARNFENTRADA  VARCHAR2(1) Indica se foi gerada NF de entrada do inventário pela 1188.            OPERACIONAL                        —
PCINVENTLOTE         CODAGREGACAO VARCHAR2(20)                                Codigo agregacao do produto.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*