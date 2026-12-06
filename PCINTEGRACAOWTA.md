# 📊 Tabela: PCINTEGRACAOWTA

### Estrutura de Colunas e Restrições

         Tabela            Coluna  Tipo/Tamanho                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWTA                ID        NUMBER                        Identificador da integração    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOWTA    ULTIMAEXECUCAO          DATE              Data da última execução da integração            OPERACIONAL                        —
PCINTEGRACAOWTA         DESCRICAO VARCHAR2(255)                            Descrição da integração            OPERACIONAL                        —
PCINTEGRACAOWTA           SERVICO  VARCHAR2(80)             Identificador do serviço da integração            OPERACIONAL                        —
PCINTEGRACAOWTA            VERSAO  VARCHAR2(20)                               Versão da integração            OPERACIONAL                        —
PCINTEGRACAOWTA        CODIGOFILA  VARCHAR2(80)                   Identificador da fila do serviço            OPERACIONAL                        —
PCINTEGRACAOWTA CODIGORETORNOFILA  VARCHAR2(80)        Identificador da fila de retorno do serviço            OPERACIONAL                        —
PCINTEGRACAOWTA            STATUS   NUMBER(1,0)                  Indicador do status da integração            OPERACIONAL                        —
PCINTEGRACAOWTA              NOME VARCHAR2(255)                                 Nome da integração            OPERACIONAL                        —
PCINTEGRACAOWTA             JOBID VARCHAR2(255)             Identificador do agendamento no Quartz            OPERACIONAL                        —
PCINTEGRACAOWTA        TIMEZONEID  NUMBER(10,0) Identificador único do Timezone para o agendamento            OPERACIONAL                        —
PCINTEGRACAOWTA      CODIGOFILIAL  VARCHAR2(80)                            Código filial vinculada            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*