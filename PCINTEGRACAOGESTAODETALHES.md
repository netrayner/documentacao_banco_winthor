# 📊 Tabela: PCINTEGRACAOGESTAODETALHES

### Estrutura de Colunas e Restrições

                    Tabela          Coluna Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOGESTAODETALHES       DATAFINAL         DATE                         Data final da execução do detalhe.            OPERACIONAL                        —
PCINTEGRACAOGESTAODETALHES              ID NUMBER(30,0)                                              Id da tabela.    CHAVE PRIMÁRIA (PK)                        —
PCINTEGRACAOGESTAODETALHES IDGESTAORECURSO NUMBER(25,0) Chave estrangeira para a tabela PCINTEGRACAOGESTAORECURSO. CHAVE ESTRANGEIRA (FK)  PCINTEGRACAOGESTAORECURSO
PCINTEGRACAOGESTAODETALHES     DATAINICIAL         DATE                       Data inicial da execução do detalhe.            OPERACIONAL                        —
PCINTEGRACAOGESTAODETALHES  STATUSEXECUCAO  NUMBER(1,0)                             Status da execução do detalhe.            OPERACIONAL                        —
PCINTEGRACAOGESTAODETALHES      NOMETHREAD VARCHAR2(60)              Nome da thread que está executando o detalhe;            OPERACIONAL                        —
PCINTEGRACAOGESTAODETALHES       DESCRICAO         CLOB                                      Descrição do detalhe;            OPERACIONAL                        —
PCINTEGRACAOGESTAODETALHES            ERRO         CLOB         Descrição em caso de falha na execução do detalhe;            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*