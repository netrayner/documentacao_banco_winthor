# 📊 Tabela: PCEXECUCAOAGENDAMENTO

### Estrutura de Colunas e Restrições

               Tabela           Coluna  Tipo/Tamanho                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCEXECUCAOAGENDAMENTO       EXECUCAOID  VARCHAR2(80)                               Identificador da execução    CHAVE PRIMÁRIA (PK)                        —
PCEXECUCAOAGENDAMENTO           CODJOB VARCHAR2(120)                                    Identificador do job            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO         CODGROUP VARCHAR2(120)                           Identificador do grupo do job            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO           STATUS  VARCHAR2(20)                                      Status da execução            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO         DTINICIO          DATE        Data e hora de início da execução do agendamento            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO            DTFIM          DATE            Data e hora final da execução do agendamento            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO          DETALHE          CLOB Maiores detalhes a respeito da execução do agendamento.            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO     DTINICIOFUSO          DATE                Hora de Início no Fuso Horário da Tarefa            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO        DTFIMFUSO          DATE                   Hora de Fim no Fuso Horário da Tarefa            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO TIMEZONESERVIDOR  VARCHAR2(80)                                Fuso Horário do Servidor            OPERACIONAL                        —
PCEXECUCAOAGENDAMENTO   TIMEZONETAREFA  VARCHAR2(80)                                  Fuso Horário da Tarefa            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*