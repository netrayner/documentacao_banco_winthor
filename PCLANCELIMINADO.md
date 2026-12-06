# 📊 Tabela: PCLANCELIMINADO

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho                                                       Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLANCELIMINADO IDLANCELIMINADO  NUMBER(8,0)              PK, código incrementado pela sequência DFSEQ_PCLANCELIMINADO            OPERACIONAL                        —
PCLANCELIMINADO  IDPLACONCONSOL  NUMBER(8,0) FK Código do plano de contas referência a tabela PCPLANOCONTACONSOLIDACAO            OPERACIONAL                        —
PCLANCELIMINADO       CODFILIAL  VARCHAR2(2)                                 Código da filial informada na rotina 2132            OPERACIONAL                        —
PCLANCELIMINADO             ANO  NUMBER(4,0)                                              Ano informado na rotina 2132            OPERACIONAL                        —
PCLANCELIMINADO         CNPJEMP VARCHAR2(14)                                                           CNPJ da empresa            OPERACIONAL                        —
PCLANCELIMINADO        CODCONTA VARCHAR2(20)                                                 Código analítico da conta            OPERACIONAL                        —
PCLANCELIMINADO           VALOR NUMBER(12,2)                                                            Saldo da conta            OPERACIONAL                        —
PCLANCELIMINADO        NATUREZA  VARCHAR2(1)                                                   natureza do saldo (C/D)            OPERACIONAL                        —
PCLANCELIMINADO     IDEMPCONSOL  NUMBER(8,0)                                            Código da empresa participante CHAVE ESTRANGEIRA (FK)          PCEMPCONSOLIDACAO
PCLANCELIMINADO   CODPLANOCONTA  NUMBER(5,0)                                                 Código do plano de contas CHAVE ESTRANGEIRA (FK)                 PCMODELOPC
PCLANCELIMINADO  CODREDUZIDO_PC VARCHAR2(12)                                                  Código reduzido da conta CHAVE ESTRANGEIRA (FK)                 PCMODELOPC

---
*Documentação gerada automaticamente.*