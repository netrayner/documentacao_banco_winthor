# 📊 Tabela: PCLIGACHEGPRODUT

### Estrutura de Colunas e Restrições

          Tabela       Coluna Tipo/Tamanho  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLIGACHEGPRODUT       NUMPED NUMBER(10,0)                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLIGACHEGPRODUT      CODPROD  NUMBER(8,0)                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLIGACHEGPRODUT       CODCLI  NUMBER(8,0)                  Sem descrição            OPERACIONAL                        —
PCLIGACHEGPRODUT QTSOLICITADA NUMBER(18,6)                  Sem descrição            OPERACIONAL                        —
PCLIGACHEGPRODUT  CODEMITENTE  NUMBER(8,0)                  Sem descrição            OPERACIONAL                        —
PCLIGACHEGPRODUT CODOPERADORA  NUMBER(8,0)                  Sem descrição            OPERACIONAL                        —
PCLIGACHEGPRODUT     AGENDADO  VARCHAR2(1)                  Sem descrição            OPERACIONAL                        —
PCLIGACHEGPRODUT          OBS VARCHAR2(80) Indica a observação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*