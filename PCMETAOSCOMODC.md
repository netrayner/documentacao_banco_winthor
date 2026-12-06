# 📊 Tabela: PCMETAOSCOMODC

### Estrutura de Colunas e Restrições

        Tabela         Coluna  Tipo/Tamanho                                                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMETAOSCOMODC        NUMMETA   NUMBER(8,0)                                                                     Campo para armazenar o código da meta    CHAVE PRIMÁRIA (PK)                        —
PCMETAOSCOMODC       TIPOMETA   NUMBER(1,0)                                                                       Campo para armazenar o tipo da meta    CHAVE PRIMÁRIA (PK)                        —
PCMETAOSCOMODC      DESCRICAO  VARCHAR2(40)                                                                 Campo para armazenar a descrição da meta.            OPERACIONAL                        —
PCMETAOSCOMODC      CODFILIAL   VARCHAR2(2)                                       Campo para armazenar o código da filial em que a meta será validada            OPERACIONAL                        —
PCMETAOSCOMODC       DTINICIO          DATE                                                            Campo para armazenar a data de inicio da meta.            OPERACIONAL                        —
PCMETAOSCOMODC          DTFIM          DATE                                                                  Campo para armazenar a data fim da meta.            OPERACIONAL                        —
PCMETAOSCOMODC            OBS VARCHAR2(200)                                                              Campo para armazenar as observações da meta.            OPERACIONAL                        —
PCMETAOSCOMODC       DTCANCEL          DATE                                                      Campo para armazenar a data do cancelamento da meta.            OPERACIONAL                        —
PCMETAOSCOMODC TODASCONDICOES   VARCHAR2(1) Campo para armazenar se para na apuração da meta o participante deve alcançar todos os critérios da meta.            OPERACIONAL                        —
PCMETAOSCOMODC       TODOSRCA   VARCHAR2(1)                                                 Campo para armazenar se todos os RCAs participam da meta.            OPERACIONAL                        —
PCMETAOSCOMODC      TODOSFUNC   VARCHAR2(1)                                         Campo para armazenar se todos os funcionários participam da meta.            OPERACIONAL                        —
PCMETAOSCOMODC       TODOSSUP   VARCHAR2(1)                                         Campo para armazenar se todos os supervisores participam da meta.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*