# 📊 Tabela: PCLOGATRIBLOTE

### Estrutura de Colunas e Restrições

        Tabela    Coluna Tipo/Tamanho    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGATRIBLOTE CODFILIAL  VARCHAR2(2)       Código da Filial            OPERACIONAL                        —
PCLOGATRIBLOTE    NUMCAR  NUMBER(8,0) Número do carregamento            OPERACIONAL                        —
PCLOGATRIBLOTE    NUMPED NUMBER(10,0)       Número do Pedido            OPERACIONAL                        —
PCLOGATRIBLOTE   CODPROD  NUMBER(6,0)      Código do Produto            OPERACIONAL                        —
PCLOGATRIBLOTE        QT NUMBER(20,6)             Quantidade            OPERACIONAL                        —
PCLOGATRIBLOTE   NUMLOTE VARCHAR2(15)         Número do lote            OPERACIONAL                        —
PCLOGATRIBLOTE   MAQUINA VARCHAR2(80)                Máquina            OPERACIONAL                        —
PCLOGATRIBLOTE   USUARIO VARCHAR2(80)                Usuário            OPERACIONAL                        —
PCLOGATRIBLOTE      DATA         DATE                   Data            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*