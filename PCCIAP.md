# 📊 Tabela: PCCIAP

### Estrutura de Colunas e Restrições

Tabela             Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCIAP          CODFILIAL  VARCHAR2(2)      Cód.Filial da apuração.    CHAVE PRIMÁRIA (PK)                        —
PCCIAP                MES  NUMBER(2,0)             Mes de apuração.    CHAVE PRIMÁRIA (PK)                        —
PCCIAP                ANO  NUMBER(4,0)             Ano de Apuração.    CHAVE PRIMÁRIA (PK)                        —
PCCIAP VLSAIDASTRIBUTADAS NUMBER(16,2) Total das saídas tributadas.            OPERACIONAL                        —
PCCIAP      VLTOTALSAIDAS NUMBER(16,2)            Total das saidas.            OPERACIONAL                        —
PCCIAP          VLCREDITO NUMBER(16,2)            Valor do crédito.            OPERACIONAL                        —
PCCIAP      VLBASECREDITO NUMBER(16,2)     Valor base para calculo.            OPERACIONAL                        —
PCCIAP            APURADO  VARCHAR2(1)       Indica se foi apurado.            OPERACIONAL                        —
PCCIAP             FRACAO  VARCHAR2(6)             Valor da Fração.    CHAVE PRIMÁRIA (PK)                        —

---
*Documentação gerada automaticamente.*