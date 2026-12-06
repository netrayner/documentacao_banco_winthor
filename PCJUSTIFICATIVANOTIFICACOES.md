# 📊 Tabela: PCJUSTIFICATIVANOTIFICACOES

### Estrutura de Colunas e Restrições

                     Tabela                Coluna   Tipo/Tamanho                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCJUSTIFICATIVANOTIFICACOES             SEQUENCIA   NUMBER(10,0)                  Sequencial de justificativa CHAVE ESTRANGEIRA (FK)             PCNOTIFICACOES
PCJUSTIFICATIVANOTIFICACOES         JUSTIFICATIVA VARCHAR2(2000)                 Justificativa da notificação            OPERACIONAL                        —
PCJUSTIFICATIVANOTIFICACOES     NUMEROSOLICITACAO   VARCHAR2(20)            Número da solicitação changepoint            OPERACIONAL                        —
PCJUSTIFICATIVANOTIFICACOES CODIGOUSUARIOINCLUSAO    NUMBER(8,0) Código do usuário da inclusão da notificação            OPERACIONAL                        —
PCJUSTIFICATIVANOTIFICACOES   CODIGOUSUARIOGESTAO    NUMBER(8,0)      Código do usuário gestor da notificação            OPERACIONAL                        —
PCJUSTIFICATIVANOTIFICACOES        MOTIVOREJEICAO VARCHAR2(2000)   Motivo da Rejeição do Recall para a Rotina            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*