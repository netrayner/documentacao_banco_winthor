# 📊 Tabela: PCLOGROTINASDESATUALIZADAS

### Estrutura de Colunas e Restrições

                    Tabela               Coluna Tipo/Tamanho                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGROTINASDESATUALIZADAS            CODROTINA VARCHAR2(40)                                Apresenta codigo da rotina            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS        VERSAOCLIENTE  NUMBER(8,0)                   Apresenta a versão da rotina do cliente            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS          MENORVERSAO  NUMBER(8,0)           Apresenta a menor versao que deve ser executada            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS           CODUSUARIO  NUMBER(4,0)                             Apresenta o codigo do usuario            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS                 DATA         DATE                             Apresnta a data de lancamento            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS       USUARIOMAQUINA VARCHAR2(30) Apresenta o usuario que esta logado na maquina da máquina            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS              MAQUINA VARCHAR2(30)                Apresenta a maquina que esta desatualizada            OPERACIONAL                        —
PCLOGROTINASDESATUALIZADAS EXECUTANDOLOCALMENTE  VARCHAR2(1)         Apresenta se o usuario esta executando localmente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*