# 📊 Tabela: PCLOGCAIXA

### Estrutura de Colunas e Restrições

    Tabela             Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGCAIXA               DATA          DATE                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA               HORA   NUMBER(2,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA             MINUTO   NUMBER(2,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA           NUMCAIXA   NUMBER(4,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA          CODFUNCCX   NUMBER(8,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA        CODFISCALCX   NUMBER(8,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA             CODCLI   NUMBER(6,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA              VALOR  NUMBER(16,3)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA          HISTORICO VARCHAR2(400)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA           NUMCUPOM  NUMBER(10,0)                                            Sem descrição            OPERACIONAL                        —
PCLOGCAIXA          EXPORTADO   VARCHAR2(1)                 Flag se a exportação ocorreu.             OPERACIONAL                        —
PCLOGCAIXA       DTEXPORTACAO          DATE Data em que a exportação do BD local ocorreu.             OPERACIONAL                        —
PCLOGCAIXA             NUMSEQ  NUMBER(10,0)                          Número de Sequência.             OPERACIONAL                        —
PCLOGCAIXA          CODFILIAL   VARCHAR2(2)                             Código da Filial.             OPERACIONAL                        —
PCLOGCAIXA MOTIVOCANCELAMENTO VARCHAR2(150)                         Motivo do cancelamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*