# 📊 Tabela: PCCONTROLEVASILHAMEEMB

### Estrutura de Colunas e Restrições

                Tabela         Coluna Tipo/Tamanho                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTROLEVASILHAMEEMB    CODCONTROLE NUMBER(10,0)            Código controle vasilhame            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      CODFILIAL  VARCHAR2(2)                     Código da filial            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB   CODVASILHAME  NUMBER(6,0)                  Código do vasilhame            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB    CODAUXILIAR NUMBER(20,0)        Codigo da embalagem vinculada            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      QTENTRADA NUMBER(22,8)     Quantidade recebida de vasilhame            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB        QTSAIDA NUMBER(22,8)        Quantidade saida de vasilhame            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB        VENDIDO  VARCHAR2(1)                Vasilhame foi vendido            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      MATRICULA  NUMBER(8,0)     Matricula do usuario que recebeu            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      DTENTRADA         DATE         Data de entrada do vasilhame            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      QTESTORNO NUMBER(22,8)    Quantidade de vasilhame estornado            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB CODFUNCESTORNO  NUMBER(8,0)   Funcionario que realizou o estorno            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB      DTESTORNO         DATE Data e hora da realização do estorno            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB MAQUINAENTRADA VARCHAR2(30)  Nome maquina que realizou o entrada            OPERACIONAL                        —
PCCONTROLEVASILHAMEEMB MAQUINAESTORNO VARCHAR2(30)  Nome maquina que realizou o estorno            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*