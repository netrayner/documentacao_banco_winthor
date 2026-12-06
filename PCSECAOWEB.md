# 📊 Tabela: PCSECAOWEB

### Estrutura de Colunas e Restrições

    Tabela             Coluna  Tipo/Tamanho      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSECAOWEB           CODSECAO  NUMBER(10,0)          Codigo da Seção    CHAVE PRIMÁRIA (PK)                        —
PCSECAOWEB          DESCRICAO VARCHAR2(100)       Descrição da Seção            OPERACIONAL                        —
PCSECAOWEB           CODDEPTO  NUMBER(10,0)   Codigo do Departamento            OPERACIONAL                        —
PCSECAOWEB QTDIASESTSEGURANCA  NUMBER(18,2)  Valor Estoque Segurança            OPERACIONAL                        —
PCSECAOWEB        SITUACAOWEB   VARCHAR2(1)              VARCHAR2(1)            OPERACIONAL                        —
PCSECAOWEB         DTCADASTRO          DATE         Data de cadastro            OPERACIONAL                        —
PCSECAOWEB         DTULTALTER          DATE Data de ultima alteração            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*