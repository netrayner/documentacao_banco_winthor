# 📊 Tabela: PCAGENDADORMALHA

### Estrutura de Colunas e Restrições

          Tabela              Coluna  Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAGENDADORMALHA   CODAGENDADORMALHA  NUMBER(10,0)               Identificador da tabela    CHAVE PRIMÁRIA (PK)                        —
PCAGENDADORMALHA           DESCRICAO VARCHAR2(250)                    Descrição da malha            OPERACIONAL                        —
PCAGENDADORMALHA DATAVIGENCIAINICIAL  TIMESTAMP(6) Data de inicio para execução da malha            OPERACIONAL                        —
PCAGENDADORMALHA   DATAVIGENCIAFINAL  TIMESTAMP(6)    Data limite para execução da malha            OPERACIONAL                        —
PCAGENDADORMALHA       CRIADOSISTEMA   VARCHAR2(1)            Malha criada pelo sistema.            OPERACIONAL                        —
PCAGENDADORMALHA       LIMITEPERIODO   VARCHAR2(1)                     Limite de período            OPERACIONAL                        —
PCAGENDADORMALHA        TIPOEXECUCAO   VARCHAR2(1)                      Tipo da execução            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*