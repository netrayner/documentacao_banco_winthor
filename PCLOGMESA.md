# 📊 Tabela: PCLOGMESA

### Estrutura de Colunas e Restrições

   Tabela           Coluna  Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGMESA            DTLOG          DATE                                     DATA do Log            OPERACIONAL                        —
PCLOGMESA             ACAO VARCHAR2(500)                                     ACAO do Log            OPERACIONAL                        —
PCLOGMESA        MATRICULA   NUMBER(8,0)                    MATRICULA para salvar no Log            OPERACIONAL                        —
PCLOGMESA         NUMFICHA  NUMBER(10,0)                     NUMFICHA para salvar no Log            OPERACIONAL                        —
PCLOGMESA          NUMORCA  NUMBER(10,0)                      NUMORCA para salvar no Log            OPERACIONAL                        —
PCLOGMESA          CODPROD   NUMBER(6,0)                      CODPROD para salvar no Log            OPERACIONAL                        —
PCLOGMESA           CODCLI   NUMBER(6,0)                       CODCLI para salvar no Log            OPERACIONAL                        —
PCLOGMESA         PROGRAMA  VARCHAR2(30)                     PROGRAMA para salvar no Log            OPERACIONAL                        —
PCLOGMESA               QT  NUMBER(18,6)                  Quantidade da venda do produto            OPERACIONAL                        —
PCLOGMESA           PVENDA  NUMBER(18,6)                       Preço de venda do produto            OPERACIONAL                        —
PCLOGMESA        CODGARCON  NUMBER(10,0) Código do garçom que está fazendo o atendimento            OPERACIONAL                        —
PCLOGMESA CODSUPERVISORLIB  NUMBER(10,0)     Código do supervisor que liberou a operação            OPERACIONAL                        —
PCLOGMESA DTENVIOSERVCARGA          DATE          Data de envio para o servidor de carga            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*