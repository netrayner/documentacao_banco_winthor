# 📊 Tabela: PCROTACOMPRAMOV

### Estrutura de Colunas e Restrições

         Tabela                      Coluna Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTACOMPRAMOV                      NUMPED NUMBER(10,0)                                       Número do pedido    CHAVE PRIMÁRIA (PK)                        —
PCROTACOMPRAMOV                 NUMTRANSENT NUMBER(10,0)                         Número da transação de entrada            OPERACIONAL                        —
PCROTACOMPRAMOV                NUMTRANSITEM NUMBER(10,0)                            Número de transação do item    CHAVE PRIMÁRIA (PK)                        —
PCROTACOMPRAMOV                     CODPROD  NUMBER(6,0)                                      Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCROTACOMPRAMOV                      NUMSEQ  NUMBER(3,0)              Número sequencial dos produtos na entrada    CHAVE PRIMÁRIA (PK)                        —
PCROTACOMPRAMOV                     CODROTA NUMBER(10,0)          Código da rota do item referenciado na PCITEM            OPERACIONAL                        —
PCROTACOMPRAMOV                   QTENTRADA NUMBER(20,6)                          Quantidade de entrada do item            OPERACIONAL                        —
PCROTACOMPRAMOV                  NUMPEDTV10 NUMBER(10,0)               Número do pedido gerado a partir da TV10            OPERACIONAL                        —
PCROTACOMPRAMOV                 NUMSEQVENDA  NUMBER(3,0)      Número sequencial dos itens gerados da venda TV10            OPERACIONAL                        —
PCROTACOMPRAMOV            DTESTORNOENTRADA         DATE                   Data de estorno da entrada de compra            OPERACIONAL                        —
PCROTACOMPRAMOV               DTESTORNOTV10         DATE              Data de estorno da nota do pedido da TV10            OPERACIONAL                        —
PCROTACOMPRAMOV        NUMTRANSDEVOLENTRADA NUMBER(10,0)       Número da transação de devolução de entrada 1302            OPERACIONAL                        —
PCROTACOMPRAMOV        DTCANCELDEVOLENTRADA         DATE           Data de cancelamento da devolução de entrada            OPERACIONAL                        —
PCROTACOMPRAMOV NUMTRANSESTORNODEVOLENTRADA NUMBER(10,0) Número da transação de estorno da devolução de entrada            OPERACIONAL                        —
PCROTACOMPRAMOV                  DTINCLUSAO         DATE          Data e hora da inclusão do registro na tabela            OPERACIONAL                        —
PCROTACOMPRAMOV                       ORDEM NUMBER(10,0)                Ordem sequencial relacionada ao CODROTA            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*