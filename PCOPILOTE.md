# 📊 Tabela: PCOPILOTE

### Estrutura de Colunas e Restrições

   Tabela        Coluna Tipo/Tamanho                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCOPILOTE       CODPROD  NUMBER(6,0)                                                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOPILOTE       NUMLOTE VARCHAR2(15)                                                                                                       Sem descrição            OPERACIONAL                        —
PCOPILOTE            QT NUMBER(20,8)                                                                                                       Sem descrição            OPERACIONAL                        —
PCOPILOTE         NUMOP  NUMBER(8,0)                                                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOPILOTE QTREQUISITADO NUMBER(20,8) Campo que armazena o valor consumido de cada lote de cada produto caso o produto seja controlado por lote            OPERACIONAL                        —
PCOPILOTE       DTBAIXA         DATE                                                                                                       Sem descrição            OPERACIONAL                        —
PCOPILOTE   FRACAOUMIDA  VARCHAR2(5)                                                                                                       Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCOPILOTE        NUMSEQ  NUMBER(4,0)                                                                               Indica sequencial das MPS.     CHAVE PRIMÁRIA (PK)                        —
PCOPILOTE    NUMLOTEORI VARCHAR2(15)                                                                                 Indica o lote de origem.             OPERACIONAL                        —
PCOPILOTE       QTPERDA NUMBER(20,8)                                                                                                       Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*