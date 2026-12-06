# 📊 Tabela: PCFILAMAISNEGENVIO

### Estrutura de Colunas e Restrições

            Tabela         Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFILAMAISNEGENVIO             ID VARCHAR2(240)                           ID da tabela    CHAVE PRIMÁRIA (PK)                        —
PCFILAMAISNEGENVIO      TRANSACAO  NUMBER(10,0) Número do pedido da PCPEDC ou PCNFSAID            OPERACIONAL                        —
PCFILAMAISNEGENVIO         FILIAL   VARCHAR2(2)                       Código da Filial            OPERACIONAL                        —
PCFILAMAISNEGENVIO  TIPOTRANSACAO  VARCHAR2(20)     Pedido, Nota, Cancelamento de Nota            OPERACIONAL                        —
PCFILAMAISNEGENVIO DTHORAOPERACAO  TIMESTAMP(6)                Data e hora da operação            OPERACIONAL                        —
PCFILAMAISNEGENVIO       OPERACAO   NUMBER(1,0)           Codigo da operação realizada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*