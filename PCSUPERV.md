# 📊 Tabela: PCSUPERV

### Estrutura de Colunas e Restrições

  Tabela            Coluna  Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSUPERV     CODSUPERVISOR   NUMBER(4,0)                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCSUPERV              NOME  VARCHAR2(40)                            Sem descrição            OPERACIONAL                        —
PCSUPERV          REGIONAL   NUMBER(2,0)                            Sem descrição            OPERACIONAL                        —
PCSUPERV        COD_CADRCA   NUMBER(4,0)                            Sem descrição            OPERACIONAL                        —
PCSUPERV           POSICAO   VARCHAR2(1)                            Sem descrição            OPERACIONAL                        —
PCSUPERV PERCPARTVENDAPREV   NUMBER(8,4)                            Sem descrição            OPERACIONAL                        —
PCSUPERV    PERCMARGEMPREV   NUMBER(8,4)                            Sem descrição            OPERACIONAL                        —
PCSUPERV        CODGERENTE   NUMBER(4,0)                            Sem descrição            OPERACIONAL                        —
PCSUPERV    TIPOSUPERVISOR   VARCHAR2(1)                            Sem descrição            OPERACIONAL                        —
PCSUPERV       PERCOMISSAO   NUMBER(4,2)                            Sem descrição            OPERACIONAL                        —
PCSUPERV        DTADMISSAO          DATE                            Sem descrição            OPERACIONAL                        —
PCSUPERV        DTDEMISSAO          DATE      Indica a data de emissão.            OPERACIONAL                        —
PCSUPERV               CPF  VARCHAR2(20)        Indica o numero do CPF.            OPERACIONAL                        —
PCSUPERV    CODCOORDENADOR  NUMBER(10,0) Indica o Coordenador de venda.            OPERACIONAL                        —
PCSUPERV             EMAIL VARCHAR2(100)            Email do supervisor            OPERACIONAL                        —
PCSUPERV        VLCORRENTE  NUMBER(22,6)        Valor do conta corrente            OPERACIONAL                        —
PCSUPERV         VLLIMCRED  NUMBER(22,6)     Valor do limite do crédito            OPERACIONAL                        —
PCSUPERV        USADEBCRED   VARCHAR2(1)           Usa débito e crédito            OPERACIONAL                        —
PCSUPERV        DTMXSALTER          DATE                            Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*