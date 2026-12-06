# 📊 Tabela: PCLFREGE113

### Estrutura de Colunas e Restrições

     Tabela          Coluna Tipo/Tamanho           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLFREGE113          CODREG NUMBER(10,0)           Código do registro.    CHAVE PRIMÁRIA (PK)                        —
PCLFREGE113    CODREGAJUSTE NUMBER(10,0) Código do registro de ajuste.            OPERACIONAL                        —
PCLFREGE113 CODPARTICIPANTE  NUMBER(6,0)       Código do participante.            OPERACIONAL                        —
PCLFREGE113          MODELO  VARCHAR2(2)                       Modelo.            OPERACIONAL                        —
PCLFREGE113           SERIE  VARCHAR2(3)                        Série.            OPERACIONAL                        —
PCLFREGE113        SUBSERIE  VARCHAR2(3)                    Sub-Série.            OPERACIONAL                        —
PCLFREGE113         NUMNOTA NUMBER(10,0)        Número da nota fiscal.            OPERACIONAL                        —
PCLFREGE113           DTDOC         DATE            Data do documento.            OPERACIONAL                        —
PCLFREGE113         CODPROD  NUMBER(9,0)            Código do produto.            OPERACIONAL                        —
PCLFREGE113     VALORAJUSTE NUMBER(16,2)              Valor do ajuste.            OPERACIONAL                        —
PCLFREGE113      CODINTERNO VARCHAR2(20)     Código interno do produto            OPERACIONAL                        —
PCLFREGE113        CHAVENFE VARCHAR2(45)                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*