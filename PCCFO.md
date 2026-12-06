# 📊 Tabela: PCCFO

### Estrutura de Colunas e Restrições

Tabela            Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
 PCCFO         CODFISCAL   NUMBER(8,0)                                            Sem descrição    CHAVE PRIMÁRIA (PK)                        —
 PCCFO           DESCCFO  VARCHAR2(60)                                            Sem descrição            OPERACIONAL                        —
 PCCFO           CODOPER   VARCHAR2(2)                                            Sem descrição            OPERACIONAL                        —
 PCCFO      DESCSINTEGRA VARCHAR2(200)                                            Sem descrição            OPERACIONAL                        —
 PCCFO   CODFISCALMASTER   NUMBER(8,0)                                            Sem descrição            OPERACIONAL                        —
 PCCFO            OBSCFO VARCHAR2(100)                                            Sem descrição            OPERACIONAL                        —
 PCCFO       CFOPINVERSO   NUMBER(8,0)                                            Sem descrição            OPERACIONAL                        —
 PCCFO ESTOQUEEMTRANSITO   VARCHAR2(1) Participa do processo de estoque em trÃ¢nsito.            OPERACIONAL                        —
 PCCFO        DTMXSALTER          DATE                                            Sem descrição            OPERACIONAL                        —
 PCCFO         DTALTERC5  TIMESTAMP(6)                                 DATA ALTERACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*