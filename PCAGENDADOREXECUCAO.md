# 📊 Tabela: PCAGENDADOREXECUCAO

### Estrutura de Colunas e Restrições

             Tabela                    Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDADOREXECUCAO CODAGENDADORMALHAEXECUCAO NUMBER(10,0)         Identificador da tabela    CHAVE PRIMÁRIA (PK)                        —
PCAGENDADOREXECUCAO         CODAGENDADORMALHA NUMBER(10,0) Código da malha a ser executada CHAVE ESTRANGEIRA (FK)           PCAGENDADORMALHA
PCAGENDADOREXECUCAO                 CODFILIAL VARCHAR2(10)                Código da filial            OPERACIONAL                        —
PCAGENDADOREXECUCAO                  TIMEZONE NUMBER(10,0)            Timezone da execução            OPERACIONAL                        —
PCAGENDADOREXECUCAO       DATAPROXIMAEXECUCAO TIMESTAMP(6) Data e hora da próxima execução            OPERACIONAL                        —
PCAGENDADOREXECUCAO                DATAINICIO TIMESTAMP(6)      Data de início da execução            OPERACIONAL                        —
PCAGENDADOREXECUCAO                   DATAFIM TIMESTAMP(6)   Data e hora final da execução            OPERACIONAL                        —
PCAGENDADOREXECUCAO          SITUACAOEXECUCAO  VARCHAR2(1)            Situação da execução            OPERACIONAL                        —
PCAGENDADOREXECUCAO                       LOG         CLOB                 Log da execução            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*