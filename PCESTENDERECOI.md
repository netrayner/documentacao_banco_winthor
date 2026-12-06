# 📊 Tabela: PCESTENDERECOI

### Estrutura de Colunas e Restrições

        Tabela       Coluna Tipo/Tamanho               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTENDERECOI    CODROTINA  NUMBER(6,0)                  Código da rotina            OPERACIONAL                        —
PCESTENDERECOI       CODUMA NUMBER(16,0)                     Código U.M.A.            OPERACIONAL                        —
PCESTENDERECOI    DTENTRADA         DATE                   Data de entrada            OPERACIONAL                        —
PCESTENDERECOI      CODPROD NUMBER(16,0)                 Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECOI  CODENDERECO NUMBER(16,0)                Código do endereço    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECOI      NUMLOTE VARCHAR2(20)                    Número do lote    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECOI        DTVAL         DATE                  Data de validade    CHAVE PRIMÁRIA (PK)                        —
PCESTENDERECOI           QT NUMBER(20,8)                        Quantidade            OPERACIONAL                        —
PCESTENDERECOI CODROTINAALT  NUMBER(6,0)     Código da rotina de alteração            OPERACIONAL                        —
PCESTENDERECOI        DTALT         DATE                 Data de alteração            OPERACIONAL                        —
PCESTENDERECOI   CODFUNCALT  NUMBER(8,0) Código do funcionário que alterou            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*