# 📊 Tabela: PCROTACLI

### Estrutura de Colunas e Restrições

   Tabela           Coluna Tipo/Tamanho                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCROTACLI          CODUSUR  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI        DIASEMANA VARCHAR2(10)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI           CODCLI  NUMBER(6,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI        SEQUENCIA  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI    PERIODICIDADE VARCHAR2(10)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI     DTPROXVISITA         DATE                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI        NUMSEMANA  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI      VLMETAVENDA NUMBER(14,2)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI              OBS VARCHAR2(60)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI      CICLOVISITA  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI       HORAVISITA  NUMBER(2,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI     MINUTOVISITA  NUMBER(2,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI  DTULTVISITAPREV         DATE                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI             SEQ1  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI             SEQ2  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI             SEQ3  NUMBER(4,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI          DATAREF         DATE                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI          NUMZONA  NUMBER(4,0)                            Indica o número da zona da rota do cliente.            OPERACIONAL                        —
PCROTACLI          DTFINAL         DATE                                 Indica a data final da rota de visita.            OPERACIONAL                        —
PCROTACLI         DTINICIO         DATE                             Indica a data de início da rota de visita.            OPERACIONAL                        —
PCROTACLI    CODUSURORIGEM  NUMBER(4,0)                Código do RCA possuidor das rotas antes a transferência            OPERACIONAL                        —
PCROTACLI   CODCOMPROMISSO  NUMBER(9,0)                                                                    Sem descrição            OPERACIONAL                        —
PCROTACLI          DIAFIXO  VARCHAR2(1)                                                            Indica se é            OPERACIONAL                        —
PCROTACLI  DTTRANSFRETORNO         DATE                               Data para retorno automático de clientes            OPERACIONAL                        —
PCROTACLI      CODUSURORIG  NUMBER(4,0) Codigo do usuário original da transferência para o retorno automático.            OPERACIONAL                        —
PCROTACLI DTPROXVISITAORIG         DATE                                Data para Cancelamento de remanejamento            OPERACIONAL                        —
PCROTACLI    SEQUENCIALOLD  NUMBER(4,0)     Valor do campo SEQUENCIAL antes de realizar a transferência de RCA            OPERACIONAL                        —
PCROTACLI       DTMXSALTER         DATE                                                                    Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*