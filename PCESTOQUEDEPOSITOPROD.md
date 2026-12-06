# 📊 Tabela: PCESTOQUEDEPOSITOPROD

### Estrutura de Colunas e Restrições

               Tabela       Coluna Tipo/Tamanho                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTOQUEDEPOSITOPROD    CODFILIAL  VARCHAR2(2)                      Código da Filial    CHAVE PRIMÁRIA (PK)                        —
PCESTOQUEDEPOSITOPROD  CODDEPOSITO NUMBER(10,0)                    Código do Depósito    CHAVE PRIMÁRIA (PK)                        —
PCESTOQUEDEPOSITOPROD      CODPROD  NUMBER(6,0)                     Código do Produto    CHAVE PRIMÁRIA (PK)                        —
PCESTOQUEDEPOSITOPROD    QTESTOQUE NUMBER(22,8)                         Qtde. Estoque            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD  QTRESERVADA NUMBER(22,8)               Qtde. Estoque Reservado            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD   QTPENDENTE NUMBER(22,8)                Qtde. Estoque Pendente            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD  QTBLOQUEADA NUMBER(22,8)               Qtde. Estoque Bloqueado            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD QTINDENIZADA NUMBER(22,8)                Qtde. Estoque Avariado            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD       DTLANC         DATE              Dt. Lançamento/Alteração            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD  CODFUNCLANC  NUMBER(8,0)       Cod. Func. Lançamento/Alteração            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD     QTMINIMA NUMBER(22,8) Qtde. minima para o item do depósito.            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD     QTMAXIMA NUMBER(22,8) Qtde. maxima para o item do depósito.            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD  CODAUXILIAR NUMBER(20,0)      Cód. Barras do item do depósito.            OPERACIONAL                        —
PCESTOQUEDEPOSITOPROD      NUMLOTE VARCHAR2(15)      Nr. do lote do item do depósito.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*