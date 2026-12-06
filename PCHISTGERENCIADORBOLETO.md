# 📊 Tabela: PCHISTGERENCIADORBOLETO

### Estrutura de Colunas e Restrições

                 Tabela           Coluna  Tipo/Tamanho            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTGERENCIADORBOLETO             ACAO  VARCHAR2(15)                Ação do usuário            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO         ENTIDADE  VARCHAR2(50)            Entidade modificada            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO MATRICULAUSUARIO   NUMBER(8,0) Código da matricula do usuario            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO           ANTIGO          CLOB                  Dados antigos            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO             NOVO          CLOB                    Dados novos            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO              OBS VARCHAR2(255)                    Observações            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO             DATA          DATE                 Data do evento            OPERACIONAL                        —
PCHISTGERENCIADORBOLETO   CODIGOENTIDADE  VARCHAR2(15)      Identificação da entidade            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*