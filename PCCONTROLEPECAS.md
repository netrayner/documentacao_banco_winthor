# 📊 Tabela: PCCONTROLEPECAS

### Estrutura de Colunas e Restrições

         Tabela        Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTROLEPECAS      NUMBONUS  NUMBER(6,0)    Número do bônus de recebimento            OPERACIONAL                        —
PCCONTROLEPECAS       CODPROD  NUMBER(6,0)        Codigo do produto recebido            OPERACIONAL                        —
PCCONTROLEPECAS          PESO NUMBER(22,8)             Peso da Peça recebida            OPERACIONAL                        —
PCCONTROLEPECAS       ID_PECA NUMBER(20,0)       Identificador único da peça    CHAVE PRIMÁRIA (PK)                        —
PCCONTROLEPECAS        NUMPED NUMBER(10,0) Número do pedido vinculo ao bonus            OPERACIONAL                        —
PCCONTROLEPECAS      EXCLUIDO  VARCHAR2(1)   informará se o produto excluido            OPERACIONAL                        —
PCCONTROLEPECAS  DATA_ENTRADA         DATE           Data da entrada da peca            OPERACIONAL                        —
PCCONTROLEPECAS   CODAUXILIAR VARCHAR2(30)        codigo auxiliar do produto            OPERACIONAL                        —
PCCONTROLEPECAS     NUMINVENT  NUMBER(8,0)              Numero do inventario            OPERACIONAL                        —
PCCONTROLEPECAS NUMTRANSVENDA NUMBER(10,0)      Numero da transacao de venda            OPERACIONAL                        —
PCCONTROLEPECAS   NUMTRANSENT NUMBER(10,0)       Numero transacao de entrada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*