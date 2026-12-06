# 📊 Tabela: PCMOVENDPENDCONFLOTE

### Estrutura de Colunas e Restrições

              Tabela            Coluna Tipo/Tamanho                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVENDPENDCONFLOTE         CODFILIAL  VARCHAR2(2)                                                Filial daoperação.            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE             NUMOS NUMBER(10,0)                                                 Ordem de serviço.            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE           CODPROD  NUMBER(6,0)                                                Código do produto.            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE           NUMLOTE VARCHAR2(15)                                                   Número do lote.            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE                QT NUMBER(20,8)                                               Quantidade do lote.            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE           CODOPER  VARCHAR2(2)                                                   CODIGO OPERAÇÃO            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE            TIPOOS  NUMBER(4,0)                                                        TIPO DA OS            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE           QTPECAS NUMBER(20,8)                  Quantidade de peças informada para peso variável            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE            QTORIG NUMBER(20,8)                                               Quantidade original            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE       CODENDERECO NUMBER(10,0)                                                Código do Endereço            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE        DESDOBRADO      CHAR(1)                                                     Desdobramento            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE INDUCAOFINALIZADA      CHAR(1)               Indentifica se a indução de lote já está finalizada            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE             DTVAL         DATE Data de validade usada para produtos que controlam validade na PK            OPERACIONAL                        —
PCMOVENDPENDCONFLOTE         DTENTRADA         DATE                                     Data de entrada dos endereços            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*