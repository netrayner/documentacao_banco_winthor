# 📊 Tabela: PCJSONBOLEPIX

### Estrutura de Colunas e Restrições

       Tabela          Coluna Tipo/Tamanho          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCJSONBOLEPIX            DATA TIMESTAMP(6)             Data geração log            OPERACIONAL                        —
PCJSONBOLEPIX            TIPO VARCHAR2(12)          Tipo geração do log            OPERACIONAL                        —
PCJSONBOLEPIX   NUMTRANSVENDA NUMBER(10,0) Numero de transação de venda            OPERACIONAL                        —
PCJSONBOLEPIX           PREST  VARCHAR2(2)                   Prestação             OPERACIONAL                        —
PCJSONBOLEPIX NOSSONUMBOLEPIX NUMBER(14,0)                Nº de bolepix            OPERACIONAL                        —
PCJSONBOLEPIX            JSON         CLOB           Json gerado na API            OPERACIONAL                        —
PCJSONBOLEPIX     INFORETORNO         CLOB                          Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*