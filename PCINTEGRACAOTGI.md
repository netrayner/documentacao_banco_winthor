# 📊 Tabela: PCINTEGRACAOTGI

### Estrutura de Colunas e Restrições

         Tabela                Coluna Tipo/Tamanho                                                Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOTGI             CODFILIAL  VARCHAR2(2)                                 Código da filial integrada com TGI            OPERACIONAL                        —
PCINTEGRACAOTGI               USUARIO VARCHAR2(50)                        Nome de usuário utilizado para logar no TGI            OPERACIONAL                        —
PCINTEGRACAOTGI                 SENHA VARCHAR2(50)                                  Senha utilizada para logar no TGI            OPERACIONAL                        —
PCINTEGRACAOTGI            CODCLIENTE VARCHAR2(11)                                  Código do cliente que utiliza TGI            OPERACIONAL                        —
PCINTEGRACAOTGI         CODEMPRESAPCP  VARCHAR2(4)                                   Código da empresa no sistema PCP            OPERACIONAL                        —
PCINTEGRACAOTGI             NOTIFICAR  VARCHAR2(1) Indica se a empresa notifica e protesta ou se protesta diretamente            OPERACIONAL                        —
PCINTEGRACAOTGI            TXCOBRANCA  NUMBER(7,2)                      Informar a taxa de cobrança cadastrada no TGI            OPERACIONAL                        —
PCINTEGRACAOTGI              CODBANCO  NUMBER(4,0)                                         Código do banco da empresa            OPERACIONAL                        —
PCINTEGRACAOTGI               AGCONTA  VARCHAR2(9)                                                  Número da agência            OPERACIONAL                        —
PCINTEGRACAOTGI              CODCONTA VARCHAR2(11)                                                    Código da conta            OPERACIONAL                        —
PCINTEGRACAOTGI              CARTEIRA  VARCHAR2(5)                       Número da carteira da empresa junto ao banco            OPERACIONAL                        —
PCINTEGRACAOTGI           NUMCONVENIO NUMBER(10,0)                       Número do convênio da empresa junto ao banco            OPERACIONAL                        —
PCINTEGRACAOTGI               CODCONF VARCHAR2(11)                                              Código interno do TGI            OPERACIONAL                        —
PCINTEGRACAOTGI VLCARTORIONOTIFICACAO  NUMBER(7,2)                                   Valor da notificação no cartório            OPERACIONAL                        —
PCINTEGRACAOTGI          BASEPRODUCAO  VARCHAR2(1)                                      Tipo da base utilizada no Tgi            OPERACIONAL                        —
PCINTEGRACAOTGI          CODFILIALCOB  VARCHAR2(2)                                Código da filial de cobrança no Tgi            OPERACIONAL                        —
PCINTEGRACAOTGI                CODCOB  VARCHAR2(4)                                  Código da cobrança enviada ao TGI            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*