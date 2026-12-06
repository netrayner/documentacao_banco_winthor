# 📊 Tabela: PCNFCAN

### Estrutura de Colunas e Restrições

 Tabela                Coluna  Tipo/Tamanho                                                                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCNFCAN           NUMTRANSENT  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN         NUMTRANSVENDA  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN          CODFUNCEMITE   NUMBER(8,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN           DATAEMISSAO          DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN           CODFUNCCANC   NUMBER(8,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN              DATACANC          DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN               VLTOTAL  NUMBER(18,3)                                                                                        Indica a condição de venda.             OPERACIONAL                        —
PCNFCAN                CODCLI   NUMBER(6,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             CODFORNEC   NUMBER(6,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN                MOTIVO  VARCHAR2(60)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN                NUMPED  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN                NUMCAR   NUMBER(8,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN          NUMPEDCOMPRA  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             CODROTINA   NUMBER(6,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             DESCRICAO VARCHAR2(120)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN               CODUSUR   NUMBER(4,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             NUMPEDRCA  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN              CODPLPAG   NUMBER(4,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN                CODCOB   VARCHAR2(4)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             CODFILIAL   VARCHAR2(2)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             ORIGEMPED   VARCHAR2(1)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             CONDVENDA   NUMBER(5,0)                                                                                        Indica a condição de venda.             OPERACIONAL                        —
PCNFCAN               TOTPESO  NUMBER(18,6)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN             TOTVOLUME  NUMBER(18,6)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN         NUMORCAFILIAL  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN               NUMORCA  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN      EXPORTADOSERVINT   VARCHAR2(1)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN   DTEXPORTACAOSERVINT          DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN      NUMTRANSVENDAECF  NUMBER(10,0)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN    IMPORTADOSERVPRINC   VARCHAR2(1)                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN DTIMPORTACAOSERVPRINC          DATE                                                                                                                 Sem descrição            OPERACIONAL                        —
PCNFCAN              HORACANC          DATE                                                                                     Indica a hora do cancelamento.             OPERACIONAL                        —
PCNFCAN             NUMPEDCLI  VARCHAR2(15)                                                                               Indica o número pedido de importação.            OPERACIONAL                        —
PCNFCAN         INTEGRACAOWMS   VARCHAR2(1)                                                                    Identificação de cancelamento de pedido de venda            OPERACIONAL                        —
PCNFCAN       DTEXPORTACAOWMS          DATE                                                                                          Data  e hora de exportação            OPERACIONAL                        —
PCNFCAN           NUMPEDAGRUP  NUMBER(10,0)                                                                                           Número do Pedido Agrupado            OPERACIONAL                        —
PCNFCAN            DTDENEGADA          DATE                                                                                                       Data denegada            OPERACIONAL                        —
PCNFCAN          HORADENEGADA          DATE                                                                                                Data e Hora denegada            OPERACIONAL                        —
PCNFCAN      POSICAOANTCANCEL   VARCHAR2(2)                                                                             Posição do pedido antes do cancelamento            OPERACIONAL                        —
PCNFCAN         CODSUPERVISOR   NUMBER(4,0)                                                                                       Indica o código do SUPERVISOR            OPERACIONAL                        —
PCNFCAN     DTABERTURAPEDPALM          DATE                                                                         Indica a Data de Abertura do Pedido no Palm            OPERACIONAL                        —
PCNFCAN          EMAILENVIADO   VARCHAR2(1)                                                                                                       EMAIL ENVIADO            OPERACIONAL                        —
PCNFCAN                TIPOFV   VARCHAR2(2)                                                                                             Tipo de Força de Vendas            OPERACIONAL                        —
PCNFCAN        CODPROMOCAOMED   NUMBER(9,0)                                                                                      Código da Promoção Medicamento            OPERACIONAL                        —
PCNFCAN           SERVICO_WTA  VARCHAR2(48)                                                       Indica a versão do serviço do WTA que inseriu aquele registro            OPERACIONAL                        —
PCNFCAN      ORIGEMINTEGRACAO  VARCHAR2(50) Campo destinado a informar a origem da integração, em caso de pedidos oriundos de integrações feitas com o WinThor.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*