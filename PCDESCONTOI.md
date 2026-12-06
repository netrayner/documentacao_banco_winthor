# 📊 Tabela: PCDESCONTOI

### Estrutura de Colunas e Restrições

     Tabela       Coluna Tipo/Tamanho                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDESCONTOI       CODIGO NUMBER(10,0)                         Indica o código da campanha de desconto.    CHAVE PRIMÁRIA (PK)                        —
PCDESCONTOI    SEQUENCIA NUMBER(10,0)                 Indica o código do item de campanha de desconto.    CHAVE PRIMÁRIA (PK)                        —
PCDESCONTOI      CODPROD  NUMBER(6,0)     Indica o código do produto do item da campanha de descontos.            OPERACIONAL                        —
PCDESCONTOI     QTMINIMA NUMBER(12,6)               Indica a quantidade mínima para efetivar desconto.            OPERACIONAL                        —
PCDESCONTOI      PERDESC NUMBER(12,6) Indica o percentual de desconto concedido ao atingir quantidade.            OPERACIONAL                        —
PCDESCONTOI  TIPOPRODUTO  VARCHAR2(1)                            Indica o tipo do produto da campanha.            OPERACIONAL                        —
PCDESCONTOI     QTMAXIMA NUMBER(12,6)        Quantidade máxima para intervalo da politica de desconto.            OPERACIONAL                        —
PCDESCONTOI       SYNCFV  VARCHAR2(1)                                                              Sem descrição            OPERACIONAL                        —
PCDESCONTOI TIPODESCONTO  VARCHAR2(2)      Define qual o tipo de desconto será aplicado para o produto            OPERACIONAL                        —
PCDESCONTOI  CODAUXILIAR NUMBER(20,0)                                   Código da Embalagem do produto            OPERACIONAL                        —
PCDESCONTOI   DTMXSALTER         DATE                                                              Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*