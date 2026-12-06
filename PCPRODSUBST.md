# 📊 Tabela: PCPRODSUBST

### Estrutura de Colunas e Restrições

     Tabela         Coluna Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODSUBST   CODPRODSUBST  NUMBER(6,0)            Indica o código do produto substituído.    CHAVE PRIMÁRIA (PK)                        —
PCPRODSUBST         NUMSEQ  NUMBER(6,0)        Indica o sequencial do produto substituído.    CHAVE PRIMÁRIA (PK)                        —
PCPRODSUBST   CODPRODSIMIL  NUMBER(6,0)                Indica o código do produto similar.    CHAVE PRIMÁRIA (PK)                        —
PCPRODSUBST    NUMPEDSUBST NUMBER(10,0) Indica o número do pedido com produto substituído.    CHAVE PRIMÁRIA (PK)                        —
PCPRODSUBST      DATASUBST         DATE                     Indica a data da substituição.            OPERACIONAL                        —
PCPRODSUBST   CODFUNCSUBST  NUMBER(8,0)    Indica o código do funcionário da substituição.            OPERACIONAL                        —
PCPRODSUBST   PTABELASUBST NUMBER(18,6)      Indica o preço de tabela produto substituído.            OPERACIONAL                        —
PCPRODSUBST PTABELASIMILAR NUMBER(18,6)       Indica o preço de tabela do produto similar.            OPERACIONAL                        —
PCPRODSUBST        QTSUBST NUMBER(14,6)                        Quantidade da substituição.            OPERACIONAL                        —
PCPRODSUBST      QTSIMILAR NUMBER(14,6)                             Quantidade do similar.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*