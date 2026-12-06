# 📊 Tabela: PCINTEGRACAOALERTA

### Estrutura de Colunas e Restrições

            Tabela                 Coluna   Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOALERTA                     ID   NUMBER(10,0)                        Chave primária da tabela    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOALERTA                   NOME  VARCHAR2(255)                                 Armazena o nome            OPERACIONAL                        —
PCINTEGRACAOALERTA          IDNOTIFICACAO   NUMBER(10,0)   Chave estrangeira pra a tabela da Notificação CHAVE ESTRANGEIRA (FK)    PCINTEGRACAONOTIFICACAO
PCINTEGRACAOALERTA        TIPONOTIFICACAO   VARCHAR2(50)                      Armazena a TIPONOTIFICACAO            OPERACIONAL                        —
PCINTEGRACAOALERTA             TIPOALERTA   VARCHAR2(50)                           Armazena o TIPOALERTA            OPERACIONAL                        —
PCINTEGRACAOALERTA                  ATIVO    VARCHAR2(1)                     Armazena o status do alerta            OPERACIONAL                        —
PCINTEGRACAOALERTA          IDROTASERVICO   NUMBER(10,0)                         Vincula o alerta a rota            OPERACIONAL                        —
PCINTEGRACAOALERTA                IDFLUXO   NUMBER(10,0)                       Vincula o alerta ao fluxo            OPERACIONAL                        —
PCINTEGRACAOALERTA            DATACRIACAO           DATE                      Data de cadastro do alerta            OPERACIONAL                        —
PCINTEGRACAOALERTA       DATAULTIMOALERTA           DATE                           Data do ultimo alerta            OPERACIONAL                        —
PCINTEGRACAOALERTA    MENSAGEMINFORMATIVA VARCHAR2(4000)          Armazena uma mensagem padrão do alerta            OPERACIONAL                        —
PCINTEGRACAOALERTA TEMPOMAXIMOSEMEXECUTAR   NUMBER(10,0)                     Armazena o tempo em minutos            OPERACIONAL                        —
PCINTEGRACAOALERTA    ALERTADESTINATARIOS VARCHAR2(4000) Guarda a lista de destinatários separados por ;            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*