# 📊 Tabela: PCLOGCADASTRO

### Estrutura de Colunas e Restrições

       Tabela           Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCADASTRO VERSAOAPLICATIVO  VARCHAR2(15)      Versão do aplicativo utilizado na ação            OPERACIONAL                        —
PCLOGCADASTRO          ESTACAO  VARCHAR2(50)                   Estação utilizada na ação            OPERACIONAL                        —
PCLOGCADASTRO      USUARIOREDE  VARCHAR2(50)              Nome do usuário de rede logado            OPERACIONAL                        —
PCLOGCADASTRO       NOMEOBJETO VARCHAR2(130)              Tabela do registros modificado            OPERACIONAL                        —
PCLOGCADASTRO             ACAO       CHAR(1) Ação realizada: A - Alteração, X - Exclusão            OPERACIONAL                        —
PCLOGCADASTRO       ROWIDCAMPO  VARCHAR2(30)                  Rowid do registro alterado            OPERACIONAL                        —
PCLOGCADASTRO         VALOROLD          CLOB             Valor anterior a ação realizada            OPERACIONAL                        —
PCLOGCADASTRO MATRICULAUSUARIO  NUMBER(22,0)  Matricula do usuário responsável pela ação            OPERACIONAL                        —
PCLOGCADASTRO    NOMEAPLICACAO  VARCHAR2(30)                    Rotina utilizada na ação            OPERACIONAL                        —
PCLOGCADASTRO          DATALOG          DATE                      Data de geração do Log            OPERACIONAL                        —
PCLOGCADASTRO        CODROTINA  NUMBER(22,0)                            Código da rotina            OPERACIONAL                        —
PCLOGCADASTRO         VALORNEW          CLOB        Valor atual da alteração no cadastro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*