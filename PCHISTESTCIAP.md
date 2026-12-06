# 📊 Tabela: PCHISTESTCIAP

### Estrutura de Colunas e Restrições

       Tabela                        Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTESTCIAP                            ID NUMBER(12,0)                          Chave única da tabela    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTCIAP                       CODPROD  NUMBER(6,0)                              Código do produto            OPERACIONAL                        —
PCHISTESTCIAP                     CODFILIAL  VARCHAR2(2)                               Código da filial            OPERACIONAL                        —
PCHISTESTCIAP                      QTPEDIDA NUMBER(22,8)                          Qtde pedida de compra            OPERACIONAL                        —
PCHISTESTCIAP                      QTESTGER NUMBER(22,8)                      Qtde de estoque gerencial            OPERACIONAL                        —
PCHISTESTCIAP                      QTRESERV NUMBER(22,8)                                 Qtde reservada            OPERACIONAL                        —
PCHISTESTCIAP                          DATA         DATE                               Data da inclusão            OPERACIONAL                        —
PCHISTESTCIAP          VLCUSTOULTIMAENTRADA NUMBER(18,6)                Custo da última entrada do CIAP            OPERACIONAL                        —
PCHISTESTCIAP             VLCUSTOFINANCEIRO NUMBER(18,6)                       Custo financeiro do CIAP            OPERACIONAL                        —
PCHISTESTCIAP  VLCUSTOULTIMAENTRADAANTERIOR NUMBER(18,6)       Custo da última entrada anterior do CIAP            OPERACIONAL                        —
PCHISTESTCIAP     VLCUSTOFINANCEIROANTERIOR NUMBER(18,6)              Custo financeiro anterior do CIAP            OPERACIONAL                        —
PCHISTESTCIAP         DATAHORAULTIMAENTRADA         DATE          Data e hora da última entrada do CIAP            OPERACIONAL                        —
PCHISTESTCIAP DATAHORAULTIMAENTRADAANTERIOR         DATE Data e hora da última entrada anterior do CIAP            OPERACIONAL                        —
PCHISTESTCIAP               QTULTIMAENTRADA NUMBER(22,8)                 Qtde da última entrada do CIAP            OPERACIONAL                        —
PCHISTESTCIAP                TIPOMERCADORIA  VARCHAR2(2)                     Tipo de mercadoria do CIAP            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*