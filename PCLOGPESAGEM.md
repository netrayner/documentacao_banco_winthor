# 📊 Tabela: PCLOGPESAGEM

### Estrutura de Colunas e Restrições

      Tabela      Coluna Tipo/Tamanho        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGPESAGEM      NUMPED NUMBER(10,0)          Número do pedido.            OPERACIONAL                        —
PCLOGPESAGEM     CODPROD  NUMBER(6,0)  Código do produto pesado.            OPERACIONAL                        —
PCLOGPESAGEM          QT NUMBER(20,6)              Qtde. pesada.            OPERACIONAL                        —
PCLOGPESAGEM     USUARIO VARCHAR2(60) Usuario que fez a pesagem.            OPERACIONAL                        —
PCLOGPESAGEM DATAPESAGEM         DATE    Data e hora da pesagem.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*