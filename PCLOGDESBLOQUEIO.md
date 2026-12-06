# 📊 Tabela: PCLOGDESBLOQUEIO

### Estrutura de Colunas e Restrições

          Tabela             Coluna  Tipo/Tamanho                                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGDESBLOQUEIO      DTDESBLOQUEIO          DATE                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO            NUMLOTE  VARCHAR2(15)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO CODFUNCDESBLOQUEIO   NUMBER(8,0)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO            CODPROD   NUMBER(6,0)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO     QTDESBLOQUEADA  NUMBER(20,6)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO     QTBLOQUEADAANT  NUMBER(20,6)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO                OBS  VARCHAR2(80)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO          HISTORICO VARCHAR2(100)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO      ESTDISPZERADO   VARCHAR2(1)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO          CODFILIAL   VARCHAR2(2)                                                                                   Sem descrição            OPERACIONAL                        —
PCLOGDESBLOQUEIO            NUMLANC   NUMBER(8,0) Contém o número do lançamento de liberação através das rotinas PCFAR1613 / PCINF1667.            OPERACIONAL                        —
PCLOGDESBLOQUEIO     NUMCERTIFICADO  VARCHAR2(15)                                                               Número do Certificado.             OPERACIONAL                        —
PCLOGDESBLOQUEIO         OBSANALISE   VARCHAR2(2)                                                               Observação da Análise.             OPERACIONAL                        —
PCLOGDESBLOQUEIO           PROGRAMA  VARCHAR2(50)                                                                    Nome do programa.             OPERACIONAL                        —
PCLOGDESBLOQUEIO           CODDEVOL   NUMBER(4,0)                                                   Contém o código motivo desbloqueio.            OPERACIONAL                        —
PCLOGDESBLOQUEIO        QTBLOQUEADA  NUMBER(20,6)      Indica a quantidade de produto que foi bloqueado a partir do estoque disponível.            OPERACIONAL                        —
PCLOGDESBLOQUEIO  QTDESBLOQUEADAANT  NUMBER(20,6)                                          Indica a quantidade Bloqueada anteriormente.            OPERACIONAL                        —
PCLOGDESBLOQUEIO          QTINDENIZ  NUMBER(20,6)                          Indica a quantidade de produto que foi colocado como avaria.            OPERACIONAL                        —
PCLOGDESBLOQUEIO       QTINDENIZANT  NUMBER(20,6)            Indica a quantidade de produto que foi colocado como avaria anteriormente.            OPERACIONAL                        —
PCLOGDESBLOQUEIO        NUMTRANSWMS  NUMBER(10,0)                                                    Numero de transação gerada no WMS.            OPERACIONAL                        —
PCLOGDESBLOQUEIO        NUMTRANSENT  NUMBER(10,0)                                                   Numero de transação de desbloqueio.            OPERACIONAL                        —
PCLOGDESBLOQUEIO           NUMBONUS  NUMBER(10,0)                                                                       Número do bônus            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*