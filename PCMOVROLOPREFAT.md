# 📊 Tabela: PCMOVROLOPREFAT

### Estrutura de Colunas e Restrições

         Tabela                 Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVROLOPREFAT                 CODCOR NUMBER(10,0)                           Código Cor            OPERACIONAL                        —
PCMOVROLOPREFAT              CODFILIAL  VARCHAR2(2)                        Código Filial            OPERACIONAL                        —
PCMOVROLOPREFAT                CODFUNC  NUMBER(6,0)                   Código Funcionário            OPERACIONAL                        —
PCMOVROLOPREFAT                CODOPER  VARCHAR2(2)                      Código Operação            OPERACIONAL                        —
PCMOVROLOPREFAT                CODPROD  NUMBER(6,0)                       Código Produto            OPERACIONAL                        —
PCMOVROLOPREFAT              DTMOVROLO         DATE                    Data Movimentação            OPERACIONAL                        —
PCMOVROLOPREFAT                 DTVENC         DATE Indica a data de vencimento do lote.            OPERACIONAL                        —
PCMOVROLOPREFAT                NUMLOTE VARCHAR2(15)             Indica o número do lote.            OPERACIONAL                        —
PCMOVROLOPREFAT                 NUMPED NUMBER(10,0)                     Número do Pedido            OPERACIONAL                        —
PCMOVROLOPREFAT                NUMROLO VARCHAR2(10)                       Número do Rolo            OPERACIONAL                        —
PCMOVROLOPREFAT                 NUMSEQ NUMBER(20,0)                    Número Sequencial            OPERACIONAL                        —
PCMOVROLOPREFAT            NUMTRANSENT NUMBER(10,0)          Número Transação de Entrada            OPERACIONAL                        —
PCMOVROLOPREFAT          NUMTRANSVENDA NUMBER(10,0)            Número Transação de Saída            OPERACIONAL                        —
PCMOVROLOPREFAT                     QT NUMBER(10,4)                           Quantidade            OPERACIONAL                        —
PCMOVROLOPREFAT DATACONSOLIDACAOPREFAT         DATE    Data Consolidação Pré Faturamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*