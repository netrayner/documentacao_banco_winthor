# 📊 Tabela: PCESTCIAP

### Estrutura de Colunas e Restrições

   Tabela                        Coluna Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTCIAP                       CODPROD  NUMBER(6,0)                      Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCESTCIAP                     CODFILIAL  VARCHAR2(2)                       Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCESTCIAP                      QTPEDIDA NUMBER(22,8)                  Qtde Pedida de compra            OPERACIONAL                        —
PCESTCIAP                      QTESTGER NUMBER(22,8)              Qtde de estoque gerencial            OPERACIONAL                        —
PCESTCIAP                      QTRESERV NUMBER(22,8)                   Quantidade Reservada            OPERACIONAL                        —
PCESTCIAP          VLCUSTOULTIMAENTRADA NUMBER(18,6)                Custo da última entrada            OPERACIONAL                        —
PCESTCIAP             VLCUSTOFINANCEIRO NUMBER(18,6)                       Custo financeiro            OPERACIONAL                        —
PCESTCIAP  VLCUSTOULTIMAENTRADAANTERIOR NUMBER(18,6)       Custo da ultima entrada anterior            OPERACIONAL                        —
PCESTCIAP     VLCUSTOFINANCEIROANTERIOR NUMBER(18,6)              Custo financeiro anterior            OPERACIONAL                        —
PCESTCIAP         DATAHORAULTIMAENTRADA         DATE          Data e hora da ultima entrada            OPERACIONAL                        —
PCESTCIAP DATAHORAULTIMAENTRADAANTERIOR         DATE Data e hora da ultima entrada anterior            OPERACIONAL                        —
PCESTCIAP               QTULTIMAENTRADA NUMBER(22,8)           Quantidade da ultima entrada            OPERACIONAL                        —
PCESTCIAP                TIPOMERCADORIA  VARCHAR2(2)                     Tipo de mercadoria            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*