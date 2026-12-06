# 📊 Tabela: PCCOMBOCLI

### Estrutura de Colunas e Restrições

    Tabela        Coluna Tipo/Tamanho                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCOMBOCLI        CODIGO NUMBER(10,0)                       Codigo sequencial            OPERACIONAL                        —
PCCOMBOCLI       PERDESC NUMBER(18,6)       Porcentagem consedida de desconto            OPERACIONAL                        —
PCCOMBOCLI       CODPROD  NUMBER(6,0)                       Codigo do produto    CHAVE PRIMÁRIA (PK)                        —
PCCOMBOCLI        CODCLI  NUMBER(6,0)                       Codigo do cliente            OPERACIONAL                        —
PCCOMBOCLI      CODCOMBO NUMBER(10,0)                      Codigo da campanha            OPERACIONAL                        —
PCCOMBOCLI     CODFILIAL  VARCHAR2(2)                        Codigo da filial            OPERACIONAL                        —
PCCOMBOCLI          DATA         DATE                      data da utilização            OPERACIONAL                        —
PCCOMBOCLI CODGRUPOCOMBO NUMBER(10,0)             codigo do grupo de campanha            OPERACIONAL                        —
PCCOMBOCLI        NUMSEQ NUMBER(20,0)            numero sequencial do produto    CHAVE PRIMÁRIA (PK)                        —
PCCOMBOCLI        NUMPED NUMBER(20,0)                        Numero do pedido    CHAVE PRIMÁRIA (PK)                        —
PCCOMBOCLI   CODAUXILIAR NUMBER(20,0) Indica o código da embalagem do produto            OPERACIONAL                        —
PCCOMBOCLI            QT  NUMBER(6,0)     Indica a quantidade do item incluso            OPERACIONAL                        —
PCCOMBOCLI    DTMXSALTER         DATE                                     Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*