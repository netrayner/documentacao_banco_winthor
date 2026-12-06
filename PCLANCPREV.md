# 📊 Tabela: PCLANCPREV

### Estrutura de Colunas e Restrições

    Tabela       Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCPREV  NUMLANCPREV NUMBER(10,0)                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLANCPREV     CODCONTA NUMBER(10,0)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV    CODFILIAL  VARCHAR2(2)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV       VLPREV NUMBER(12,2)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV          DIA  NUMBER(2,0)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV    HISTORICO VARCHAR2(40)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV   HISTORICO2 VARCHAR2(40)                               Sem descrição            OPERACIONAL                        —
PCLANCPREV TIPOPARCEIRO  VARCHAR2(1)   Tipo do parceiro do lançamento.            OPERACIONAL                        —
PCLANCPREV  CODPARCEIRO  NUMBER(8,0) Código do parceiro do lançamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*