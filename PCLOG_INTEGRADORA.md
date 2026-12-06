# 📊 Tabela: PCLOG_INTEGRADORA

### Estrutura de Colunas e Restrições

           Tabela                        Coluna   Tipo/Tamanho                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOG_INTEGRADORA                     NUMPEDRCA   NUMBER(10,0)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                       CODUSUR    NUMBER(4,0)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                        CGCCLI   VARCHAR2(18)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA             DTABERTURAPEDPALM           DATE                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                           MSG VARCHAR2(2000)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                          DATA           DATE                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                           SEQ   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                        PVENDA   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                       PTABELA   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                         PBASE   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA             PVENDA_SEMIMPOSTO   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA            PTABELA_SEMIMPOSTO   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA              PBASE_SEMIMPOSTO   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                       TIPOLOG    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA  PERMITIRVENDAINTERESTADUALPF    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA  PERMITIRVENDAESTADUALPFCOMIE    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA  PERMITIRVENDAESTADUALPFSEMIE    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA   CALCESTDISPCOMQTMINAUTOSERV    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA              USAINTEGRACAOWMS    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                    TIPOBROKER   VARCHAR2(10)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA              CALCULARIPIVENDA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA   UTILIZACONTROLEMEDICAMENTOS    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                        BROKER    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA      UTILIZAVENDAPOREMBALAGEM    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA             PRECOPOREMBALAGEM    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA              TIPOPRECIFICACAO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           VALIDAALVARAPORITEM    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         ARREDONDAQTEMBALFRIOS    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           ACEITAVENDASEMESTFV    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA       ORIGEMCUSTOFILIALRETIRA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA      NAOUSARAUTDEBCREDPOLDESC    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA               ACEITADESCTMKFV    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA      ACEITAVENDARCASEMSALDOFV    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         TIPOAVALIACAOCOMISSAO    NUMBER(2,0)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA        CONSIDERARCOMISSAOZERO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA BLOQUEARPEDIDOSABAIXOVLMINIMO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           TIPOIMPORTACAOVENDA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA       SOMACREDITOCLIPRINCIPAL    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           USABNFLIMITECREDITO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA      ACEITAVENDAAVISTACLIBLOQ    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA   VALIDARPOLITICASDESCCLIBLOQ    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         VERIFICABLOQUEIOSEFAZ    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA          VLMAXVENDABONIFICMES   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA        ACEITAVENDASEMDTVENCFV    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA               PERMAXDESCVENDA   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA  OBRIGATORIOVINCULARTV5COMTV1    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA SEPARARPRODCOMRESTRICAOTRANSP    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                 USAABATIMENTO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA             PERCMAXABATIMENTO   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           UTILIZAROTEIRIZACAO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA    ATUALIZAROTANOMOMENTOVENDA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         VALIDARPRECOVENDATV20    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA            VLMINVENDABKFILIAL   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA      MONTARKITAUTOMATICAMENTE    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                    VLMINVENDA   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA             MODEMISSAONFETV14    VARCHAR2(3)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                BLOQPEDLIMCRED    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA        ABATIMENTODEBITARCCRCA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA          NUMREGIAOBALCAOINTER    VARCHAR2(4)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                  VLMINVENDAFV   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA               VLMINVENDABNFFV   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA        VALIDAVLMINVENDABALCAO    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         INFORMARECEBEDORVENDA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                    UTILIZANFE    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                USACODCLIVENDA    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA              SEPARARPRODCOMST    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           VERIFICAESTOQUECONT    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA               VALIDARCLISEFAZ    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA            RESERVARESTOQUETV7    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         BLOQPEDABAIXOMARGEMFV    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA         GERARCREDITOINDENIZFV    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA           CODCONTADESPINDENIZ   NUMBER(10,0)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA                NUMMAXITENSNFE   NUMBER(10,0)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA       CON_VERIFICAESTOQUECONT    VARCHAR2(2)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA            IMPOSTOCOMISSAORCA    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA            VALIDARALVARAVENDA    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA    PERCACRESCIMOTELEMARKETING   NUMBER(18,6)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA  USAREGIAOFILIALVENDAINTEREST    VARCHAR2(1)                                                   Sem descrição            OPERACIONAL                        —
PCLOG_INTEGRADORA GERADESPESATRANSFMESMORADICAL    VARCHAR2(1) Parâmetro GERADESPESATRANSFMESMORADICAL da rotina 132            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*