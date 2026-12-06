# 📊 Tabela: PCPAIFILHO

### Estrutura de Colunas e Restrições

    Tabela        Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPAIFILHO       CODOPER  VARCHAR2(2) Tipo da operação que está sendo realizada\t\t\t            OPERACIONAL                        —
PCPAIFILHO       CODPROD  VARCHAR2(6)                               Código do produto            OPERACIONAL                        —
PCPAIFILHO   NUMTRANSENT NUMBER(10,0)                  Número da Transação de Entrada            OPERACIONAL                        —
PCPAIFILHO NUMTRANSVENDA NUMBER(10,0)                    Número da Transação de Saida            OPERACIONAL                        —
PCPAIFILHO        NUMPED NUMBER(10,0)                                Número do pedido            OPERACIONAL                        —
PCPAIFILHO            QT NUMBER(20,6)                Quantidade do produto convertido            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*