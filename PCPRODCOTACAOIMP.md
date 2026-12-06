# 📊 Tabela: PCPRODCOTACAOIMP

### Estrutura de Colunas e Restrições

          Tabela            Coluna Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODCOTACAOIMP CODPRODCOTACAOIMP  NUMBER(8,0)                           Chave primária    CHAVE PRIMÁRIA (PK)                        —
PCPRODCOTACAOIMP        NUMCOTACAO  NUMBER(8,0)                        Número da cotação CHAVE ESTRANGEIRA (FK)               PCCOTACAOIMP
PCPRODCOTACAOIMP         CODFILIAL  VARCHAR2(2)                         Código da filial            OPERACIONAL                        —
PCPRODCOTACAOIMP           CODPROD  NUMBER(6,0)                        Código do produto            OPERACIONAL                        —
PCPRODCOTACAOIMP         DESCRICAO VARCHAR2(40)                     Descrição do produto            OPERACIONAL                        —
PCPRODCOTACAOIMP          QTPEDIDA NUMBER(14,4)                        Quantidade pedida            OPERACIONAL                        —
PCPRODCOTACAOIMP        QTSUGESTAO NUMBER(14,4)                      Quantidade sugerida            OPERACIONAL                        —
PCPRODCOTACAOIMP      PEDIDOGERADO      CHAR(1) Flag verificando se o pedido foi emitido            OPERACIONAL                        —
PCPRODCOTACAOIMP           UNIDADE      CHAR(2)                       Unidade do produto            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*