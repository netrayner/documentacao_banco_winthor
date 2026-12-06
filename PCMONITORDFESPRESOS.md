# 📊 Tabela: PCMONITORDFESPRESOS

### Estrutura de Colunas e Restrições

             Tabela              Coluna Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMONITORDFESPRESOS        NUMTRANSACAO NUMBER(10,0)                      Transação do documento    CHAVE PRIMÁRIA (PK)                        —
PCMONITORDFESPRESOS             TIPOMOV  VARCHAR2(2)        Tipo do movimento (entrada ou saída)    CHAVE PRIMÁRIA (PK)                        —
PCMONITORDFESPRESOS             TIPODOC  VARCHAR2(2)              Tipo do documento (NF, CT, MD)    CHAVE PRIMÁRIA (PK)                        —
PCMONITORDFESPRESOS DATAULTIMAALTERACAO         DATE Data/ hora da última interação no documento            OPERACIONAL                        —
PCMONITORDFESPRESOS     ULTIMA_SITUACAO NUMBER(10,0)                Última situação do documento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*