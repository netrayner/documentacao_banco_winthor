# 📊 Tabela: PCCONTACENTROCUSTO

### Estrutura de Colunas e Restrições

            Tabela            Coluna Tipo/Tamanho                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTACENTROCUSTO          CODCONTA NUMBER(10,0)          Código da Conta Gerencial.    CHAVE PRIMÁRIA (PK)                        —
PCCONTACENTROCUSTO    CODCENTROCUSTO NUMBER(10,0)          Código do Centro de Custo.            OPERACIONAL                        —
PCCONTACENTROCUSTO        PERCRATEIO NUMBER(10,6) Percentual de Rateio do lançamento.            OPERACIONAL                        —
PCCONTACENTROCUSTO CODIGOCENTROCUSTO VARCHAR2(40)           Código do centro de custo    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*