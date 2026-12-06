# 📊 Tabela: PCPERGUNTAS

### Estrutura de Colunas e Restrições

     Tabela       Coluna  Tipo/Tamanho                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERGUNTAS  CODPERGUNTA   NUMBER(6,0)       Indica o código da pergunta.    CHAVE PRIMÁRIA (PK)                        —
PCPERGUNTAS    DESCRICAO VARCHAR2(150)    Indica a descrição da pergunta.            OPERACIONAL                        —
PCPERGUNTAS         TIPO   NUMBER(1,0)         Indica o tipo da pergunta.            OPERACIONAL                        —
PCPERGUNTAS QUALIFICACAO   VARCHAR2(1) Indica a pergunta de qualificação.            OPERACIONAL                        —
PCPERGUNTAS    AVALIACAO   VARCHAR2(1)    Indica a pergunta de avaliação.            OPERACIONAL                        —
PCPERGUNTAS        ATIVO   VARCHAR2(1)      Indica a pergunta esta ativa.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*