# 📊 Tabela: PCLOGBENSPATRIMONIAIS

### Estrutura de Colunas e Restrições

               Tabela       Coluna   Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGBENSPATRIMONIAIS       COLUNA   VARCHAR2(30)                  Nome da coluna alterada            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS    TIPOVALOR    VARCHAR2(1)                  Tipo de dados da coluna            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS     VALORNUM   NUMBER(28,8)                      Valor numérico novo            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS  VALORNUMANT   NUMBER(28,8)                  Valor numérico anterior            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS    VALORALFA VARCHAR2(1500)                  Valor alfanumérico novo            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS VALORALFAANT VARCHAR2(1500)              Valor alfanumérico anterior            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS      CODFUNC    NUMBER(8,0) Matrícula do usuário que alterou o campo            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS         DATA           DATE                        Data da alteração            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS  OBSERVACOES  VARCHAR2(100)                       Observações gerais            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS      MAQUINA   VARCHAR2(64)            Estação de trabalho utilizada            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS     PROGRAMA   VARCHAR2(64)                       Programa utilizado            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS     TERMINAL   VARCHAR2(30)                         Terminal da rede            OPERACIONAL                        —
PCLOGBENSPATRIMONIAIS       OSUSER   VARCHAR2(30)           Usuário no Sistema Operacional            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*