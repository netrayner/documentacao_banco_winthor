# 📊 Tabela: PCPERGUNTA

### Estrutura de Colunas e Restrições

    Tabela       Coluna  Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPERGUNTA  CODPESQUISA   NUMBER(8,0)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPERGUNTA  CODPERGUNTA   NUMBER(8,0)                          Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCPERGUNTA     PERGUNTA VARCHAR2(200)                          Sem descrição            OPERACIONAL                        —
PCPERGUNTA TIPORESPOSTA   VARCHAR2(1)                          Sem descrição            OPERACIONAL                        —
PCPERGUNTA    ENCADEADA   VARCHAR2(1)                          Sem descrição            OPERACIONAL                        —
PCPERGUNTA       MODULO   NUMBER(3,0) Indica o modulo da pergunta.            OPERACIONAL                        —
PCPERGUNTA   CODSERVICO   NUMBER(6,0)  Indica o código do serviço.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*