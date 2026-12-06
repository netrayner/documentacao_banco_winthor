# 📊 Tabela: PCLOGPKGESTOQUE

### Estrutura de Colunas e Restrições

         Tabela              Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPKGESTOQUE       NUMTRANSVENDA NUMBER(10,0) Número da transação de entrada            OPERACIONAL                        —
PCLOGPKGESTOQUE         NUMTRANSENT NUMBER(10,0)   Número da transação de saída            OPERACIONAL                        —
PCLOGPKGESTOQUE           CODFILIAL  VARCHAR2(2)         Código Filial de Venda            OPERACIONAL                        —
PCLOGPKGESTOQUE     CODFILIALRETIRA  VARCHAR2(2)           Código Filial Retira            OPERACIONAL                        —
PCLOGPKGESTOQUE         CODFILIALNF  VARCHAR2(2)      Código Filial Nota Fiscal            OPERACIONAL                        —
PCLOGPKGESTOQUE             CODPROD  NUMBER(6,0)             Código do  produto            OPERACIONAL                        —
PCLOGPKGESTOQUE              NUMSEQ NUMBER(20,0)            Número de sequencia            OPERACIONAL                        —
PCLOGPKGESTOQUE        NUMTRANSITEM NUMBER(18,0)    Número da transação do item            OPERACIONAL                        —
PCLOGPKGESTOQUE                  QT NUMBER(20,6)           Quantidade Gerencial            OPERACIONAL                        —
PCLOGPKGESTOQUE              QTCONT NUMBER(20,6)            Quantidade Contábil            OPERACIONAL                        —
PCLOGPKGESTOQUE            QTAVARIA NUMBER(20,6)              Quantidade Avária            OPERACIONAL                        —
PCLOGPKGESTOQUE         QTBLOQUEADA NUMBER(20,6)           Quantidade Bloqueada            OPERACIONAL                        —
PCLOGPKGESTOQUE             CODOPER  VARCHAR2(2)                Código operação            OPERACIONAL                        —
PCLOGPKGESTOQUE              STATUS  VARCHAR2(2)                         Status            OPERACIONAL                        —
PCLOGPKGESTOQUE MOVESTOQUEGERENCIAL  VARCHAR2(1)    Movimenta Estoque Gerencial            OPERACIONAL                        —
PCLOGPKGESTOQUE  MOVESTOQUECONTABIL  VARCHAR2(1)     Movimenta Estoque Contábil            OPERACIONAL                        —
PCLOGPKGESTOQUE            MENSAGEM         CLOB               Mensagem de erro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*