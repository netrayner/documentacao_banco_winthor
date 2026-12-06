# 📊 Tabela: PCCENTROCUSTOPRODUCAOI

### Estrutura de Colunas e Restrições

                Tabela    Coluna Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCENTROCUSTOPRODUCAOI   MAQUINA NUMBER(10,0) Código do Centro de Custo    CHAVE PRIMÁRIA (PK)                        —
PCCENTROCUSTOPRODUCAOI    NUMSEQ  NUMBER(4,0)     Sequencia de inclusão    CHAVE PRIMÁRIA (PK)                        —
PCCENTROCUSTOPRODUCAOI IDRECURSO NUMBER(10,0)    ID recurso de produção    CHAVE PRIMÁRIA (PK)                        —
PCCENTROCUSTOPRODUCAOI CODFILIAL  VARCHAR2(2)          Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCCENTROCUSTOPRODUCAOI        QT NUMBER(18,6)                Quantidade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*