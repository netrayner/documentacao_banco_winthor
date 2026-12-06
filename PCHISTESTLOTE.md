# 📊 Tabela: PCHISTESTLOTE

### Estrutura de Colunas e Restrições

       Tabela      Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTESTLOTE   CODFILIAL  VARCHAR2(2)                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTLOTE     CODPROD  NUMBER(6,0)                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTLOTE        DATA         DATE                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTLOTE          QT NUMBER(22,8)                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE       QTEST NUMBER(22,8)                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE    QTRESERV NUMBER(22,8)                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE QTBLOQUEADA NUMBER(22,8)                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE   QTINDENIZ NUMBER(22,8)                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE   DTGERACAO         DATE                                                                                            Sem descrição            OPERACIONAL                        —
PCHISTESTLOTE     NUMLOTE VARCHAR2(15)                                                                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCHISTESTLOTE QTINDUSTRIA NUMBER(20,6) Campo destinado a quantidade de produtos que está em poder da indústria, aguardando liberação.            OPERACIONAL                        —
PCHISTESTLOTE QTCROSSDOCK NUMBER(22,8)                                                                  Saldo Estoque em Crossdocking            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*