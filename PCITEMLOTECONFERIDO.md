# 📊 Tabela: PCITEMLOTECONFERIDO

### Estrutura de Colunas e Restrições

             Tabela                Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCITEMLOTECONFERIDO             CODFILIAL  VARCHAR2(2)                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO                NUMPED NUMBER(10,0)                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO               CODPROD  NUMBER(6,0)                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO               NUMLOTE VARCHAR2(15)                                                                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO                QTCONF NUMBER(20,6)                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO           CODFUNCCONF  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO            CODFUNCSEP  NUMBER(8,0)                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO              DATACONF         DATE                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO           NUMTRANSENT NUMBER(10,0)                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO       PAGTOANTECIPADO  VARCHAR2(1)                                                                 Sem descrição            OPERACIONAL                        —
PCITEMLOTECONFERIDO NUMVOLUMESCONFERENCIA  NUMBER(4,0)                 Indica a quantidade de volumes confereido de itens.            OPERACIONAL                        —
PCITEMLOTECONFERIDO           CODCERTIFIC  NUMBER(8,0) Indica o código do certif que o lote em conferencia esta vinculado.            OPERACIONAL                        —
PCITEMLOTECONFERIDO                NUMCAR  NUMBER(8,0)                                             Número do Carregamento.    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO              NUMCAIXA VARCHAR2(10)                                         Número de caixas conferidas    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO                NUMSEQ NUMBER(20,0)                                                Número de sequencia.    CHAVE PRIMÁRIA (PK)                        —
PCITEMLOTECONFERIDO              QTRESERV NUMBER(21,8)              Quantidade reservada do lote na conferência do pedido.            OPERACIONAL                        —
PCITEMLOTECONFERIDO            QTINDUZIDA NUMBER(20,6)                            Quantidade induzida no mapa de separação            OPERACIONAL                        —
PCITEMLOTECONFERIDO            DTVALIDADE         DATE                                                       data validade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*