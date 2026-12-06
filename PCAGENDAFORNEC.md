# 📊 Tabela: PCAGENDAFORNEC

### Estrutura de Colunas e Restrições

        Tabela           Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDAFORNEC        CODFORNEC   NUMBER(6,0)                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC     CODCOMPRADOR   NUMBER(8,0)                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC    PERIODICIDADE   NUMBER(4,0)                                         Sem descrição            OPERACIONAL                        —
PCAGENDAFORNEC        DIASEMANA   NUMBER(2,0)                                         Sem descrição            OPERACIONAL                        —
PCAGENDAFORNEC  DTPROXIMAVISITA          DATE                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC              OBS VARCHAR2(100)                                         Sem descrição            OPERACIONAL                        —
PCAGENDAFORNEC       HORAVISITA   NUMBER(2,0)                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC     MINUTOVISITA   NUMBER(2,0)                                         Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC USAPERIODICIDADE   VARCHAR2(1)                 Usa agenda por periocidade.            OPERACIONAL                        —
PCAGENDAFORNEC        CODFILIAL   VARCHAR2(2) Apresenta o código da filial do agendamento    CHAVE PRIMÁRIA (PK)                        —
PCAGENDAFORNEC    HORAVISITAFIM   NUMBER(2,0)                                         Sem descrição            OPERACIONAL                        —
PCAGENDAFORNEC  MINUTOVISITAFIM   NUMBER(2,0)                                         Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*