# 📊 Tabela: PCPRODUSUR

### Estrutura de Colunas e Restrições

    Tabela     Coluna Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRODUSUR     CODIGO  NUMBER(8,0)                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPRODUSUR     CODCLI  NUMBER(6,0)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR    CODUSUR  NUMBER(4,0)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR    CODPROD  NUMBER(6,0)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR DATAINICIO         DATE                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR    DATAFIM         DATE                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR QTMAXVENDA NUMBER(20,6)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR  NUMREGIAO  NUMBER(4,0)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR   TIPOCOTA  VARCHAR2(1)                      Sem descrição            OPERACIONAL                        —
PCPRODUSUR  GRUPOCOTA  NUMBER(8,0) Indica o grupo de cotas.            OPERACIONAL                        —
PCPRODUSUR DTMXSALTER         DATE                      Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*