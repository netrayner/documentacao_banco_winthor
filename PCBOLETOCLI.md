# 📊 Tabela: PCBOLETOCLI

### Estrutura de Colunas e Restrições

     Tabela      Coluna Tipo/Tamanho                                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBOLETOCLI      CODCLI  NUMBER(6,0)                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI NOSSONUMBCO VARCHAR2(30)                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI     POSICAO  VARCHAR2(1)                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI      NUMPED NUMBER(10,0)                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI       BANCO  NUMBER(4,0)                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI        DATA         DATE                                                         Sem descrição            OPERACIONAL                        —
PCBOLETOCLI    CODBARRA VARCHAR2(44) Campo para armazenar o valor do código de barras do boleto.            OPERACIONAL                        —
PCBOLETOCLI    LINHADIG VARCHAR2(65)  Campo para armazenar o valor da linha digitável do boleto.            OPERACIONAL                        —
PCBOLETOCLI   CODFILIAL  VARCHAR2(2)       Gravar o código da filial, amarrado ao boleto gerado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*