# 📊 Tabela: PCDIVERGENCIASPREENT

### Estrutura de Colunas e Restrições

              Tabela                Coluna Tipo/Tamanho     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDIVERGENCIASPREENT           NUMTRANSENT NUMBER(10,0)    Transação de entrada    CHAVE PRIMÁRIA (PK)                        —
PCDIVERGENCIASPREENT                NUMSEQ NUMBER(10,0)       Sequencia do item    CHAVE PRIMÁRIA (PK)                        —
PCDIVERGENCIASPREENT               CODPROD NUMBER(10,0)       Codigo do produto    CHAVE PRIMÁRIA (PK)                        —
PCDIVERGENCIASPREENT               NUMLOTE VARCHAR2(15)          Numero do Lote            OPERACIONAL                        —
PCDIVERGENCIASPREENT                NUMPED  NUMBER(9,0)        Numero de pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT      PRECOBRUTOPEDIDO NUMBER(18,6)  Preço de compra pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT        PERCDESCPEDIDO NUMBER(18,6)         Desconto pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT    PRECOLIQUIDOPEDIDO NUMBER(18,6)    Preço liquido pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT PRECOMERCADORIAPEDIDO NUMBER(18,6) Preço mercadoria pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT            QTDEPEDIDO NUMBER(20,6)       Quantidade pedido            OPERACIONAL                        —
PCDIVERGENCIASPREENT        PRECOBRUTONOTA NUMBER(18,6)    Preço de compra nota            OPERACIONAL                        —
PCDIVERGENCIASPREENT          PERCDESCNOTA NUMBER(18,6)           Desconto nota            OPERACIONAL                        —
PCDIVERGENCIASPREENT      PRECOLIQUIDONOTA NUMBER(18,6)      Preço liquido nota            OPERACIONAL                        —
PCDIVERGENCIASPREENT   PRECOMERCADORIANOTA NUMBER(18,6)   Preço mercadoria nota            OPERACIONAL                        —
PCDIVERGENCIASPREENT              QTDENOTA NUMBER(20,6)         Quantidade nota            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*