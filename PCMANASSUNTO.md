# 📊 Tabela: PCMANASSUNTO

### Estrutura de Colunas e Restrições

      Tabela             Coluna Tipo/Tamanho                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMANASSUNTO         CODASSUNTO  NUMBER(6,0)                                                    Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCMANASSUNTO            ASSUNTO VARCHAR2(30)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO           CODSETOR  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO             PRAZO1  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO             PRAZO2  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO             PRAZO3  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO           CODFUNC1  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO           CODFUNC2  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO           CODFUNC3  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO           CODFUNC4  NUMBER(8,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO             PRAZO4  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO              COPIA  VARCHAR2(1)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO         PRAZOSETOR  NUMBER(6,0)                                                    Sem descrição            OPERACIONAL                        —
PCMANASSUNTO CODOPERCOMUNICACAO  NUMBER(8,0)                        Indica o operador comunicação.             OPERACIONAL                        —
PCMANASSUNTO              ATIVO  VARCHAR2(1)               Indica se o registro esta ativo/inativo.            OPERACIONAL                        —
PCMANASSUNTO         GERAAGENDA  VARCHAR2(1) Gera Agenda automaticamente ao gerar uma manifestação.            OPERACIONAL                        —
PCMANASSUNTO            INTERNO  VARCHAR2(1)                                  Manifestação Interna.            OPERACIONAL                        —
PCMANASSUNTO         OBRIGAQTDE  VARCHAR2(1)                                      Obriga Quantidade            OPERACIONAL                        —
PCMANASSUNTO         DTMXSALTER         DATE                                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*