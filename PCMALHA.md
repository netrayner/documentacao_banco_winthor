# 📊 Tabela: PCMALHA

### Estrutura de Colunas e Restrições

 Tabela               Coluna  Tipo/Tamanho                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMALHA             CODMALHA   NUMBER(6,0)                            Descricao coluna CODMALHA    CHAVE PRIMÁRIA (PK)                        —
PCMALHA            DESCRICAO VARCHAR2(100)                           Descricao coluna DESCRICAO            OPERACIONAL                        —
PCMALHA  TEMPOMAXIMOEXECUCAO  NUMBER(10,0)                 Descricao coluna TEMPOMAXIMOEXECUCAO            OPERACIONAL                        —
PCMALHA        CRIADOSISTEMA   VARCHAR2(1)                       Descricao coluna CRIADOSISTEMA            OPERACIONAL                        —
PCMALHA DATAPRIMEIRAEXECUCAO          DATE                Descricao coluna DATAPRIMEIRAEXECUCAO            OPERACIONAL                        —
PCMALHA   DATAULTIMAEXECUCAO          DATE                  Descricao coluna DATAULTIMAEXECUCAO            OPERACIONAL                        —
PCMALHA      LIMITEUTILIZADO   VARCHAR2(1) Informacao do qual limite a malha pode ser executada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*