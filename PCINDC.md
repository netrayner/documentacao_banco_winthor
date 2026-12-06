# 📊 Tabela: PCINDC

### Estrutura de Colunas e Restrições

Tabela          Coluna Tipo/Tamanho                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINDC      NUMINDENIZ NUMBER(10,0)                                                                  Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCINDC            DATA         DATE                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         VLTOTAL NUMBER(12,2)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC          CODCLI  NUMBER(6,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC       CODFILIAL  VARCHAR2(2)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         TOTPESO NUMBER(12,3)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC       TOTVOLUME NUMBER(12,4)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC        NUMITENS  NUMBER(4,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC     CODEMITENTE  NUMBER(8,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         NUMNOTA NUMBER(10,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         POSICAO  VARCHAR2(1)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC          NUMPED NUMBER(10,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC     TIPOINDENIZ  VARCHAR2(1)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         CODUSUR  NUMBER(4,0)                                                                  Sem descrição            OPERACIONAL                        —
PCINDC         DTDEVOL         DATE                             Data da Devolução da troca/indenização.             OPERACIONAL                        —
PCINDC    CODFUNCDEVOL  NUMBER(8,0) Código do Funcionário que efetuou a Devolução da troca/indenização.             OPERACIONAL                        —
PCINDC      DTEXCLUSAO         DATE                              Data da Exclusão da troca/indenização.             OPERACIONAL                        —
PCINDC CODFUNCEXCLUSAO  NUMBER(8,0)  Código do Funcionário que efetuou a Exclusão da troca/indenização.             OPERACIONAL                        —
PCINDC          NUMCAR  NUMBER(8,0)                                     Indica o numero do carregamento.            OPERACIONAL                        —
PCINDC             OBS VARCHAR2(80)                                  Indica a observação da indenização.            OPERACIONAL                        —
PCINDC      DTMXSALTER         DATE                                                                  Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*