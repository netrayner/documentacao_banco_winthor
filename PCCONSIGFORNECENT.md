# 📊 Tabela: PCCONSIGFORNECENT

### Estrutura de Colunas e Restrições

           Tabela          Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONSIGFORNECENT     NUMTRANSENT NUMBER(10,0)  Transação de entrada tipo E    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNECENT   NUMTRANSVENDA NUMBER(10,0)    Transação de saída tipo 5    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNECENT NUMTRANSENTORIG NUMBER(10,0)  Transação de entrada tipo A            OPERACIONAL                        —
PCCONSIGFORNECENT         CODPROD NUMBER(10,0)            Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNECENT          NUMSEQ NUMBER(10,0)        Sequêncial de entrada    CHAVE PRIMÁRIA (PK)                        —
PCCONSIGFORNECENT            QTDE NUMBER(18,6) Quantidade da entrada tipo E            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*