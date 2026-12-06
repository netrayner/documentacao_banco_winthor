# 📊 Tabela: PCINTEGRACAOATUALIZABD

### Estrutura de Colunas e Restrições

                Tabela                  Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOATUALIZABD        DATAHORAEXECUCAO         DATE                           Data e hora da execução            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                      ID NUMBER(10,0)                              Coluna sequencial ID    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOATUALIZABD               MATRICULA  NUMBER(8,0)         Matricula do usuário que fez a integração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                 MAQUINA VARCHAR2(50)                     Hostname que fez a integração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                      IP VARCHAR2(60)                  HostAddress que fez a integração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                    JSON         CLOB                         JSON que fez a integração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                  OPCOES VARCHAR2(50) Tabela e coluna que foram alteradas na integração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD QTDREGISTROSATUALIZADOS  NUMBER(8,0)                    Quantidade de linhas alteradas            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD  QTDREGISTROSANTERIORES  NUMBER(8,0) Quantidade de linhas solicitadas a para alteração            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD                NOVADATA         DATE                    Data que foi alterada os dados            OPERACIONAL                        —
PCINTEGRACAOATUALIZABD            VERSAOROTINA VARCHAR2(60)        Nome e versão da rotina que fez o registro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*