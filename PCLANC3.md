# 📊 Tabela: PCLANC3

### Estrutura de Colunas e Restrições

 Tabela                  Coluna Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANC3                  NUMPED NUMBER(10,0)                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLANC3                   PREST  VARCHAR2(3)                                               Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCLANC3                DTPEDIDO         DATE                                               Sem descrição            OPERACIONAL                        —
PCLANC3               CODFORNEC  NUMBER(6,0)                                               Sem descrição            OPERACIONAL                        —
PCLANC3               HISTORICO VARCHAR2(40)                                               Sem descrição            OPERACIONAL                        —
PCLANC3              HISTORICO2 VARCHAR2(40)                                               Sem descrição            OPERACIONAL                        —
PCLANC3                  DTVENC         DATE                                               Sem descrição            OPERACIONAL                        —
PCLANC3               CODFILIAL  VARCHAR2(2)                                               Sem descrição            OPERACIONAL                        —
PCLANC3                  INDICE  VARCHAR2(1)                                               Sem descrição            OPERACIONAL                        —
PCLANC3                   VALOR NUMBER(14,2)                                               Sem descrição            OPERACIONAL                        —
PCLANC3                   MOEDA  VARCHAR2(1)                                               Sem descrição            OPERACIONAL                        —
PCLANC3                   PRAZO  NUMBER(6,0)                                                 .            OPERACIONAL                        —
PCLANC3              ROTINALANC  NUMBER(6,0) Indica o número da rotina que alterou o registro.            OPERACIONAL                        —
PCLANC3               VLDESPFIN NUMBER(18,6)           Valor da despesa financeira da parcela.            OPERACIONAL                        —
PCLANC3                  RECNUM  NUMBER(8,0)                Número do título de contas a pagar            OPERACIONAL                        —
PCLANC3               FORMAPGTO  VARCHAR2(2)        Forma de pagamento do controle de embarque            OPERACIONAL                        —
PCLANC3                    TIPO  NUMBER(3,0)          Define o tipo de Contas a Pagar previsto            OPERACIONAL                        —
PCLANC3                CODCONTA NUMBER(10,0)                                   Código da conta            OPERACIONAL                        —
PCLANC3                   CONTA VARCHAR2(40)                                             Conta            OPERACIONAL                        —
PCLANC3           DTCOMPETENCIA         DATE                               Data da competência            OPERACIONAL                        —
PCLANC3 RATEIOCENTROCUSTOMANUAL  VARCHAR2(1)                  Rateio manual de centro de custo            OPERACIONAL                        —
PCLANC3             CODCOBSEFAZ  VARCHAR2(4)                       Código de cobrança da Sefaz            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*