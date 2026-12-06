# 📊 Tabela: PCONBOARDDIVCONTENT

### Estrutura de Colunas e Restrições

             Tabela       Coluna  Tipo/Tamanho                         Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCONBOARDDIVCONTENT    IDCONTENT   NUMBER(6,0)                          Código do Conteúdo    CHAVE PRIMÁRIA (PK)                        —
PCONBOARDDIVCONTENT        IDDIV   NUMBER(6,0) Código da DIV a qual o Conteúdo pertence FK            OPERACIONAL                        —
PCONBOARDDIVCONTENT    SEQUENCIA   NUMBER(6,0)                       Sequencia do Conteúdo            OPERACIONAL                        —
PCONBOARDDIVCONTENT   COMPONENTE  VARCHAR2(20)                 Identificação do Componente            OPERACIONAL                        —
PCONBOARDDIVCONTENT      BASE64I          CLOB                 Ícone Principal do Conteúdo            OPERACIONAL                        —
PCONBOARDDIVCONTENT     BASE64II          CLOB              Ícone Secundário do Componente            OPERACIONAL                        —
PCONBOARDDIVCONTENT       TITULO VARCHAR2(200)                          Título do Conteúdo            OPERACIONAL                        —
PCONBOARDDIVCONTENT    DESCRICAO VARCHAR2(200)                       Descrição do Conteúdo            OPERACIONAL                        —
PCONBOARDDIVCONTENT  OBSERVACAOI VARCHAR2(300)                                Observação I            OPERACIONAL                        —
PCONBOARDDIVCONTENT OBSERVACAOII VARCHAR2(300)                               Observação II            OPERACIONAL                        —
PCONBOARDDIVCONTENT         ACAO VARCHAR2(100)                                Nome da Ação            OPERACIONAL                        —
PCONBOARDDIVCONTENT      CHECKED   VARCHAR2(1)                                 Selecionado            OPERACIONAL                        —
PCONBOARDDIVCONTENT       STATUS   VARCHAR2(1)                        Status do Componente            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*