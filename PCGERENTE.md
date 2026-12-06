# 📊 Tabela: PCGERENTE

### Estrutura de Colunas e Restrições

   Tabela             Coluna  Tipo/Tamanho                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGERENTE         CODGERENTE   NUMBER(4,0)                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCGERENTE        NOMEGERENTE  VARCHAR2(40)                                    Sem descrição            OPERACIONAL                        —
PCGERENTE         VLCORRENTE  NUMBER(22,6)                Valor do conta corrente            OPERACIONAL                        —
PCGERENTE          VLLIMCRED  NUMBER(22,6)             Valor do limite do crédito            OPERACIONAL                        —
PCGERENTE         USADEBCRED   VARCHAR2(1)                   Usa débito e crédito            OPERACIONAL                        —
PCGERENTE         COD_CADRCA   NUMBER(4,0) Código de RCA que representa o gerente            OPERACIONAL                        —
PCGERENTE                CPF  VARCHAR2(20)                         CPF do Gerente            OPERACIONAL                        —
PCGERENTE              EMAIL VARCHAR2(100)                       email do Gerente            OPERACIONAL                        —
PCGERENTE               TIPO   VARCHAR2(1)                        Tipo de Gerente            OPERACIONAL                        —
PCGERENTE CODGERENTESUPERIOR   NUMBER(4,0)             Código do Gerente Superior            OPERACIONAL                        —
PCGERENTE         DTMXSALTER          DATE                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*