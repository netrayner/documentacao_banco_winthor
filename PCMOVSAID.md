# 📊 Tabela: PCMOVSAID

### Estrutura de Colunas e Restrições

   Tabela        Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVSAID     CODFILIAL  VARCHAR2(2)                          Cód.Filial.    CHAVE PRIMÁRIA (PK)                        —
PCMOVSAID   NUMTRANSENT NUMBER(10,0)                   Num.Trans.Entrada.    CHAVE PRIMÁRIA (PK)                        —
PCMOVSAID NUMTRANSVENDA NUMBER(10,0)                     Num.Trans.Saida.    CHAVE PRIMÁRIA (PK)                        —
PCMOVSAID       CODPROD  NUMBER(6,0)                         Cód.Produto.    CHAVE PRIMÁRIA (PK)                        —
PCMOVSAID          DATA         DATE                                Data.            OPERACIONAL                        —
PCMOVSAID        QTCONT NUMBER(20,6)                            Qt.saída.            OPERACIONAL                        —
PCMOVSAID     NUMSEQENT  NUMBER(5,0) Número sequencial do item na entrada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*