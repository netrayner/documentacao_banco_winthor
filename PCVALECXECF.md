# 📊 Tabela: PCVALECXECF

### Estrutura de Colunas e Restrições

     Tabela             Coluna  Tipo/Tamanho                           Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVALECXECF            NUMVALE  NUMBER(10,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVALECXECF             DTLANC          DATE                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF               TIPO   VARCHAR2(1)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF          HISTORICO VARCHAR2(200)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF            CODFUNC   NUMBER(8,0)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF           NUMCAIXA   NUMBER(4,0)                                           Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCVALECXECF             CODCOB   VARCHAR2(4)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF              VALOR  NUMBER(12,2)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF       CODFUNCFECHA   NUMBER(8,0)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF           CODBANCO   NUMBER(4,0)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF      NUMSERIEEQUIP  VARCHAR2(30)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF            DTFECHA          DATE                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF          IMPORTADO   VARCHAR2(1)                                           Sem descrição            OPERACIONAL                        —
PCVALECXECF          CODCRECLI   NUMBER(6,0)                  Indica o crédito de cliente.            OPERACIONAL                        —
PCVALECXECF          EXPORTADO   VARCHAR2(1)                 Flag se a exportação ocorreu.            OPERACIONAL                        —
PCVALECXECF       DTEXPORTACAO          DATE Data em que a exportação do BD local ocorreu.            OPERACIONAL                        —
PCVALECXECF NUMFECHAMENTOMOVCX  NUMBER(10,0)                          Numero de fechamento            OPERACIONAL                        —
PCVALECXECF      DTMOVIMENTOCX          DATE                            Data de fechamento            OPERACIONAL                        —
PCVALECXECF          NUMMALOTE  VARCHAR2(40)                              Número do malote            OPERACIONAL                        —
PCVALECXECF           NUMLACRE  VARCHAR2(40)                               Número do lacre            OPERACIONAL                        —
PCVALECXECF      CODUSURAUTORI  NUMBER(13,0)                                           Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*