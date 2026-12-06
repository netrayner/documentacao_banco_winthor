# 📊 Tabela: PCENTVEICULO

### Estrutura de Colunas e Restrições

      Tabela          Coluna Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCENTVEICULO   CODENTVEICULO NUMBER(10,0)                 Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCENTVEICULO            DATA         DATE                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO     CODFUNCLANC  NUMBER(8,0)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO           PLACA VARCHAR2(20)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO              UF  VARCHAR2(2)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO CODFORNECTRANSP  NUMBER(6,0)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO   NOMEMOTORISTA VARCHAR2(60)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO     TIPOVEICULO VARCHAR2(10)                 Sem descrição            OPERACIONAL                        —
PCENTVEICULO      DTCADASTRO         DATE                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*