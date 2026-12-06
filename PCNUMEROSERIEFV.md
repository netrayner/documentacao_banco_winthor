# 📊 Tabela: PCNUMEROSERIEFV

### Estrutura de Colunas e Restrições

         Tabela            Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNUMEROSERIEFV         NUMPEDRCA NUMBER(10,0)               Define o número do pedido do RCA            OPERACIONAL                        —
PCNUMEROSERIEFV           CODUSUR  NUMBER(4,0)                         Define o código do RCA            OPERACIONAL                        —
PCNUMEROSERIEFV         CODFILIAL  VARCHAR2(2)                      Define o código da Filial            OPERACIONAL                        —
PCNUMEROSERIEFV            NUMPED NUMBER(10,0)                      Define o número do pedido            OPERACIONAL                        —
PCNUMEROSERIEFV           CODPROD  NUMBER(6,0)                     Define o código do Produto            OPERACIONAL                        —
PCNUMEROSERIEFV            NUMSEQ NUMBER(20,0)                     Define o número sequencial            OPERACIONAL                        —
PCNUMEROSERIEFV          NUMSERIE VARCHAR2(30)                       Define o número de série            OPERACIONAL                        —
PCNUMEROSERIEFV DTABERTURAPEDPALM         DATE Indica a data de inicio da digitação do pedido            OPERACIONAL                        —
PCNUMEROSERIEFV            CGCCLI VARCHAR2(18)                        Indica o CGC do cliente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*