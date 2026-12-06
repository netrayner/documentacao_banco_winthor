# 📊 Tabela: PCDICIONARIO

### Estrutura de Colunas e Restrições

      Tabela              Coluna   Tipo/Tamanho                                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDICIONARIO          NOMEOBJETO  VARCHAR2(100)                                                                                                      Nome da tabela    CHAVE PRIMÁRIA (PK)                        —
PCDICIONARIO           DESCRICAO  VARCHAR2(150)                                                                                                 Descrição da tabela            OPERACIONAL                        —
PCDICIONARIO SQLOBTEMREGEXCLUIDO  VARCHAR2(100) SQL usado na pesquisa para obter os registros excluídos. Se vazio indica que os registros são excluídos fisicamente            OPERACIONAL                        —
PCDICIONARIO      DATALANCAMENTO           DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCDICIONARIO         SQLEXCLUSAO VARCHAR2(1000)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCDICIONARIO          DTCADASTRO           DATE                                                                                                    Data de cadastro            OPERACIONAL                        —
PCDICIONARIO   SQLOBTEMACESSO131  VARCHAR2(500)                                                                       CONTEM SCRIPT DE ACESSO A DADOS DA ROTINA 131            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*