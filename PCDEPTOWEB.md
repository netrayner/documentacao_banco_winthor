# 📊 Tabela: PCDEPTOWEB

### Estrutura de Colunas e Restrições

    Tabela             Coluna  Tipo/Tamanho       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDEPTOWEB           CODDEPTO  NUMBER(10,0)    Código do Departamento    CHAVE PRIMÁRIA (PK)                        —
PCDEPTOWEB          DESCRICAO VARCHAR2(100) Descrição do Departamento            OPERACIONAL                        —
PCDEPTOWEB QTDIASESTSEGURANCA  NUMBER(18,2)   Valor Estoque Segurança            OPERACIONAL                        —
PCDEPTOWEB        SITUACAOWEB   VARCHAR2(1)               VARCHAR2(1)            OPERACIONAL                        —
PCDEPTOWEB         DTCADASTRO          DATE          Data de cadastro            OPERACIONAL                        —
PCDEPTOWEB         DTULTALTER          DATE  Data da ultima alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*