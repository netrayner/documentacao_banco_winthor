# 📊 Tabela: PCACOESRELACIONADAS

### Estrutura de Colunas e Restrições

             Tabela             Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCACOESRELACIONADAS CODACAORELACIONADA   NUMBER(4,0)                  Código da ação relacionada    CHAVE PRIMÁRIA (PK)                        —
PCACOESRELACIONADAS          CODROTINA   NUMBER(4,0)      Código da rotina que utiliza esta ação    CHAVE PRIMÁRIA (PK)                        —
PCACOESRELACIONADAS         TITULOACAO VARCHAR2(100)                              Título do ação            OPERACIONAL                        —
PCACOESRELACIONADAS             INDICE   NUMBER(4,0)    Índice para ordenação de criação da ação            OPERACIONAL                        —
PCACOESRELACIONADAS              ATIVO       CHAR(1)         Informa se a ação esta ativa ou não            OPERACIONAL                        —
PCACOESRELACIONADAS  CODROTINAEXECUTAR   NUMBER(4,0) Código da rotina que será executada na ação            OPERACIONAL                        —
PCACOESRELACIONADAS      PARAMEXECUCAO VARCHAR2(100)          Parâmetros para execução da rotina            OPERACIONAL                        —
PCACOESRELACIONADAS         DTCADASTRO          DATE                             Data de cadatro            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*