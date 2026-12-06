# 📊 Tabela: PCMOVETAPA

### Estrutura de Colunas e Restrições

    Tabela           Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVETAPA            NUMOP   NUMBER(8,0)                Número da Ordem de Produção.    CHAVE PRIMÁRIA (PK)                        —
PCMOVETAPA              OBS VARCHAR2(200)         Observação da movimentada da etapa.            OPERACIONAL                        —
PCMOVETAPA         CODETAPA   NUMBER(6,0)      Código da etapa utilizada na produção.    CHAVE PRIMÁRIA (PK)                        —
PCMOVETAPA        CODFILIAL   VARCHAR2(2)               Código da filial da produção.    CHAVE PRIMÁRIA (PK)                        —
PCMOVETAPA         DTINICIO          DATE                Data Inicio da Movimentação.            OPERACIONAL                        —
PCMOVETAPA            DTFIM          DATE                 Data Final da movimentação.            OPERACIONAL                        —
PCMOVETAPA         SITUACAO   VARCHAR2(1)          Situação da Etapa na movimentação.            OPERACIONAL                        —
PCMOVETAPA         DTCANCEL          DATE       Data do Cancelamento da Movimentação.            OPERACIONAL                        —
PCMOVETAPA    CODFUNCCANCEL   NUMBER(8,0)    Funcionario que realizou o cancelamento.            OPERACIONAL                        —
PCMOVETAPA      CODFUNCLANC   NUMBER(8,0)       Funcionario que lancou a movimetação.            OPERACIONAL                        —
PCMOVETAPA DTPREVISAOINICIO          DATE   Data e Hora em que a etapa será iniciada.            OPERACIONAL                        —
PCMOVETAPA  DTPREVISAOFINAL          DATE Data e Hora em que a etapa será finalizada.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*