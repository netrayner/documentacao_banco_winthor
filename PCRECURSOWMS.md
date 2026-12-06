# 📊 Tabela: PCRECURSOWMS

### Estrutura de Colunas e Restrições

      Tabela         Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECURSOWMS     CODRECURSO  NUMBER(8,0)                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCRECURSOWMS      DESCRICAO VARCHAR2(60)                            Sem descrição            OPERACIONAL                        —
PCRECURSOWMS    CODAUXILIAR VARCHAR2(30)                            Sem descrição            OPERACIONAL                        —
PCRECURSOWMS    TIPORECURSO  VARCHAR2(1)                            Sem descrição            OPERACIONAL                        —
PCRECURSOWMS      VALORHORA NUMBER(12,6)                            Sem descrição            OPERACIONAL                        —
PCRECURSOWMS RECURSOPROPRIO  VARCHAR2(1)                            Sem descrição            OPERACIONAL                        —
PCRECURSOWMS      CODFILIAL  VARCHAR2(3)              Filial do serviço            OPERACIONAL                        —
PCRECURSOWMS          ATIVO  VARCHAR2(1) Indica se o serviço está ativo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*