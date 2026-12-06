# 📊 Tabela: PCWMSLOGTABELASINVENT

### Estrutura de Colunas e Restrições

               Tabela  Coluna  Tipo/Tamanho Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCWMSLOGTABELASINVENT  TABELA VARCHAR2(100)         Nome tabela            OPERACIONAL                        —
PCWMSLOGTABELASINVENT    ACAO  VARCHAR2(50)      Ação executada            OPERACIONAL                        —
PCWMSLOGTABELASINVENT USUARIO  VARCHAR2(50)             Usuário            OPERACIONAL                        —
PCWMSLOGTABELASINVENT    DATA          DATE    Data de execução            OPERACIONAL                        —
PCWMSLOGTABELASINVENT  ROTINA  VARCHAR2(50)      Nome da rotina            OPERACIONAL                        —
PCWMSLOGTABELASINVENT     OBS VARCHAR2(200)     Observção extra            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*