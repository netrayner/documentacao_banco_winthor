# 📊 Tabela: PCFORNECCOTACAOIMP

### Estrutura de Colunas e Restrições

            Tabela           Coluna   Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFORNECCOTACAOIMP  CODFORNECCOTIMP    NUMBER(8,0)                                   Sequencial da tabela    CHAVE PRIMÁRIA (PK)                        —
PCFORNECCOTACAOIMP       NUMCOTACAO    NUMBER(8,0)                                      Número da cotação CHAVE ESTRANGEIRA (FK)               PCCOTACAOIMP
PCFORNECCOTACAOIMP        CODFORNEC    NUMBER(8,0)                                   Código do fornecedor            OPERACIONAL                        —
PCFORNECCOTACAOIMP       FORNECEDOR   VARCHAR2(60)                                     Nome do fornecedor            OPERACIONAL                        —
PCFORNECCOTACAOIMP       OBSERVACAO VARCHAR2(4000)                                             Observação            OPERACIONAL                        —
PCFORNECCOTACAOIMP         INCOTERM    VARCHAR2(5)                                Código INCOTERM - Frete            OPERACIONAL                        —
PCFORNECCOTACAOIMP         CODMOEDA    NUMBER(6,0)                                        Código da moeda            OPERACIONAL                        —
PCFORNECCOTACAOIMP PERCADIANTAMENTO   NUMBER(22,8)              Percentual de pagamento tipo adiantamento            OPERACIONAL                        —
PCFORNECCOTACAOIMP       PERCAVISTA   NUMBER(22,8)                   Percentual de pagamento tipo à vista            OPERACIONAL                        —
PCFORNECCOTACAOIMP       PERCAPRAZO   NUMBER(22,8)                   Percentual de pagamento tipo a prazo            OPERACIONAL                        —
PCFORNECCOTACAOIMP        VLCOTACAO   NUMBER(18,6) Valor da cotação da moeda no dia da cotação do produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*