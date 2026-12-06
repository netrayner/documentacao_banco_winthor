# 📊 Tabela: PCCORTEFILHO

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCORTEFILHO         CODPROD  NUMBER(6,0)                  Cód. Produto    CHAVE PRIMÁRIA (PK)                        —
PCCORTEFILHO          NUMSEQ NUMBER(20,0)                Num. Sequencia    CHAVE PRIMÁRIA (PK)                        —
PCCORTEFILHO      QTSEPARADA  NUMBER(8,2)                Qtde. separada            OPERACIONAL                        —
PCCORTEFILHO       QTCORTADA  NUMBER(8,2)                 Qtde. cortada            OPERACIONAL                        —
PCCORTEFILHO      DATA_CORTE         DATE                 Data do corte            OPERACIONAL                        —
PCCORTEFILHO          NUMCAR  NUMBER(8,0)             Num. Carregamento    CHAVE PRIMÁRIA (PK)                        —
PCCORTEFILHO         CODFUNC  NUMBER(8,0) Cod. Funcinario de lançamento            OPERACIONAL                        —
PCCORTEFILHO          NUMPED  NUMBER(8,0)              Numero do pedido    CHAVE PRIMÁRIA (PK)                        —
PCCORTEFILHO     CODFUNCCONF  NUMBER(8,0)            Cód. Do conferente            OPERACIONAL                        —
PCCORTEFILHO      CODFUNCSEP  NUMBER(8,0)             Cod. Do separador            OPERACIONAL                        —
PCCORTEFILHO       CODFILIAL  VARCHAR2(2)                   Cód. Filial            OPERACIONAL                        —
PCCORTEFILHO          QTORIG NUMBER(20,6)                Qtde. original            OPERACIONAL                        —
PCCORTEFILHO         QTFALTA  NUMBER(8,2)                 Qtd. Faltante            OPERACIONAL                        —
PCCORTEFILHO          MOTIVO VARCHAR2(80)               Motivo do corte            OPERACIONAL                        —
PCCORTEFILHO          CODCLI  NUMBER(6,0)                   Cód cliente            OPERACIONAL                        —
PCCORTEFILHO         CODUSUR  NUMBER(4,0)                      Cód. Rca            OPERACIONAL                        —
PCCORTEFILHO DTFINALCHECKOUT         DATE Data. De finalizacao da conf.            OPERACIONAL                        —
PCCORTEFILHO       CODROTINA  NUMBER(6,0)  Rotina geradora do registros            OPERACIONAL                        —
PCCORTEFILHO            HORA  NUMBER(2,0)                 Hora do corte            OPERACIONAL                        —
PCCORTEFILHO          MINUTO  NUMBER(2,0)               Minuto do corte            OPERACIONAL                        —
PCCORTEFILHO       CONDVENDA  NUMBER(5,0)                 Tipo de venda            OPERACIONAL                        —
PCCORTEFILHO  CODEMITENTEPED  NUMBER(8,0)            Emitente do pedido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*