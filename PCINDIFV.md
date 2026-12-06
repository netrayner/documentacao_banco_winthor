# 📊 Tabela: PCINDIFV

### Estrutura de Colunas e Restrições

  Tabela        Coluna   Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDIFV    CODINDENIZ   NUMBER(10,0)                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDIFV       CODPROD    NUMBER(6,0)                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDIFV            QT   NUMBER(20,6)                                                 Sem descrição            OPERACIONAL                        —
PCINDIFV        PVENDA   NUMBER(12,3)                                                 Sem descrição            OPERACIONAL                        —
PCINDIFV           OBS   VARCHAR2(60)                                                 Sem descrição            OPERACIONAL                        —
PCINDIFV OBSERVACAO_PC VARCHAR2(4000)                                                 Sem descrição            OPERACIONAL                        —
PCINDIFV    DTINCLUSAO           DATE                        Data de Inclusão no registro            OPERACIONAL                        —
PCINDIFV   DTALTERACAO           DATE                       Data de Alteração no registro            OPERACIONAL                        —
PCINDIFV      RECOLHER    VARCHAR2(1) Informa se o produto avariado é para ser recolhido.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*