# 📊 Tabela: PCDICIONARIOFILTRO

### Estrutura de Colunas e Restrições

            Tabela          Coluna  Tipo/Tamanho                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDICIONARIOFILTRO       CODROTINA  NUMBER(22,0)    Código da rotina que utiliza o filtro            OPERACIONAL                        —
PCDICIONARIOFILTRO   NOMEOBJETOPAI VARCHAR2(100)                       Nome da tabela pai    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOFILTRO NOMEOBJETOFILHO VARCHAR2(100)                     Nome da tabela filho    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOFILTRO  NOMECAMPOFILHO VARCHAR2(100) Nome do campo filho utilizando no filtro    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIOFILTRO      DTCADASTRO          DATE                         Data de cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*