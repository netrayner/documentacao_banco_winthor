# 📊 Tabela: PCWMSBALANCALEITURA

### Estrutura de Colunas e Restrições

             Tabela      Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSBALANCALEITURA        TIPO  VARCHAR2(2)                Tipo            OPERACIONAL                        —
PCWMSBALANCALEITURA        DATA         DATE                Data            OPERACIONAL                        —
PCWMSBALANCALEITURA    TERMINAL VARCHAR2(50)            Terminal            OPERACIONAL                        —
PCWMSBALANCALEITURA TERMINALCLI VARCHAR2(50)         Terminalcli            OPERACIONAL                        —
PCWMSBALANCALEITURA      ROTINA  NUMBER(6,0)              Rotina            OPERACIONAL                        —
PCWMSBALANCALEITURA   MATRICULA  NUMBER(8,0)           Matricula            OPERACIONAL                        —
PCWMSBALANCALEITURA SOLICITACAO  VARCHAR2(2)         Solicitação            OPERACIONAL                        —
PCWMSBALANCALEITURA      STATUS  VARCHAR2(2)              Status            OPERACIONAL                        —
PCWMSBALANCALEITURA     LEITURA NUMBER(18,6)             Leitura            OPERACIONAL                        —
PCWMSBALANCALEITURA     RETORNO VARCHAR2(80)             Retorno            OPERACIONAL                        —
PCWMSBALANCALEITURA     APELIDO VARCHAR2(80)             Apelido            OPERACIONAL                        —
PCWMSBALANCALEITURA   ID_SESSAO       NUMBER         ID da Seção            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*