# 📊 Tabela: PCITEMPECACONFERIDO

### Estrutura de Colunas e Restrições

             Tabela    Coluna Tipo/Tamanho              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITEMPECACONFERIDO CODFILIAL  VARCHAR2(2)          Código filial do pedido    CHAVE PRIMÁRIA (PK)                        —
PCITEMPECACONFERIDO    NUMPED NUMBER(10,0) Número do pedido vinculo a venda    CHAVE PRIMÁRIA (PK)                        —
PCITEMPECACONFERIDO   CODPROD  NUMBER(6,0)                codigo do produto    CHAVE PRIMÁRIA (PK)                        —
PCITEMPECACONFERIDO    QTCONF NUMBER(20,6)             Quantidade conferida            OPERACIONAL                        —
PCITEMPECACONFERIDO   ID_PECA NUMBER(20,0)      Identificador único da peça    CHAVE PRIMÁRIA (PK)                        —
PCITEMPECACONFERIDO    NUMSEQ NUMBER(20,0)               Sequencia do item.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*