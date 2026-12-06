# 📊 Tabela: PCMONITORTRIBUTARIOLISTATABELA

### Estrutura de Colunas e Restrições

                        Tabela             Coluna   Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMONITORTRIBUTARIOLISTATABELA       TABELAORIGEM   VARCHAR2(30)         Tabela de origem            OPERACIONAL                        —
PCMONITORTRIBUTARIOLISTATABELA   TABELATEMPORARIA   VARCHAR2(30)        Tabela temporária            OPERACIONAL                        —
PCMONITORTRIBUTARIOLISTATABELA      TABELAMONITOR   VARCHAR2(30)        Tabela do monitor            OPERACIONAL                        —
PCMONITORTRIBUTARIOLISTATABELA  TABELADEPENDENCIA   VARCHAR2(30)   Tabela de dependência             OPERACIONAL                        —
PCMONITORTRIBUTARIOLISTATABELA             INDICE VARCHAR2(4000)         Índice utilizado            OPERACIONAL                        —
PCMONITORTRIBUTARIOLISTATABELA DATAHORAATUALIZACO           DATE Data hora de atualização            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*