# 📊 Tabela: PCESTENDERECO

### Estrutura de Colunas e Restrições

       Tabela        Coluna Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTENDERECO   CODENDERECO NUMBER(10,0)                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECO       CODPROD  NUMBER(6,0)                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECO            QT NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO   QTBLOQUEADA NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO      QTRESERV NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO   QTPENDSAIDA NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO QTPENDENTRADA NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO         DTVAL         DATE                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO       NUMLOTE VARCHAR2(15)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO  DTFABRICACAO         DATE Data de fabricação do produto.            OPERACIONAL                        —
PCESTENDERECO      QTCANCEL NUMBER(16,6)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO   MOVPENDENTE  VARCHAR2(1)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO     CODIGOUMA NUMBER(14,0)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO   QTULTINVENT NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO      QTESTANT NUMBER(20,8)                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO   DTULTINVENT         DATE                            Sem descrição            OPERACIONAL                        —
PCESTENDERECO     DTENTRADA         DATE      Indica a data de entrada.            OPERACIONAL                        —
PCESTENDERECO         TESTE  VARCHAR2(2) Data de fabricação do produto.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*