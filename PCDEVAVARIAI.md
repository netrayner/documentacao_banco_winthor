# 📊 Tabela: PCDEVAVARIAI

### Estrutura de Colunas e Restrições

      Tabela        Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEVAVARIAI NUMTRANSVENDA NUMBER(10,0)                     Transação de saída avaria.    CHAVE PRIMÁRIA (PK)                        —
PCDEVAVARIAI       CODPROD  NUMBER(6,0) Código do produto que será devolvido em avaria    CHAVE PRIMÁRIA (PK)                        —
PCDEVAVARIAI      QTAVARIA NUMBER(20,6)              Qtde. Avariada que será devolvida            OPERACIONAL                        —
PCDEVAVARIAI     CODFILIAL  VARCHAR2(2)                                            Sem descrição            OPERACIONAL                        —
PCDEVAVARIAI       NUMLOTE VARCHAR2(15)                     Indica o código da filial.            OPERACIONAL                        —
PCDEVAVARIAI        NUMSEQ NUMBER(10,0)                Numero de sequencia lançamento.    CHAVE PRIMÁRIA (PK)                        —
PCDEVAVARIAI   NUMTRANSENT NUMBER(20,0) Número de transação da Nota Fiscal de Entrada.            OPERACIONAL                        —
PCDEVAVARIAI   CODDEPOSITO NUMBER(10,0)                             Código do Depósito            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*