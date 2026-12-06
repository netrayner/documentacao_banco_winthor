# 📊 Tabela: PCSYSTAXLOGALT

### Estrutura de Colunas e Restrições

        Tabela              Coluna Tipo/Tamanho                                                   Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCSYSTAXLOGALT                DATA         DATE                                       Data e hora da inclusão do log.            OPERACIONAL                        —
PCSYSTAXLOGALT                  ID NUMBER(20,0)                                             Identificação do registro    CHAVE PRIMÁRIA (PK)                        —
PCSYSTAXLOGALT             CODPROD  NUMBER(6,0)                                                     Código do Produto            OPERACIONAL                        —
PCSYSTAXLOGALT           CODFIGURA  NUMBER(8,0)                                        Código da Figura de tributação            OPERACIONAL                        —
PCSYSTAXLOGALT              ORIGEM VARCHAR2(30)                             Identificação da origem do log registrado            OPERACIONAL                        —
PCSYSTAXLOGALT          CODCENARIO VARCHAR2(12)                                Código do cenário da tributação Systax            OPERACIONAL                        —
PCSYSTAXLOGALT                 NCM VARCHAR2(15)                                                         Código do Ncm            OPERACIONAL                        —
PCSYSTAXLOGALT           SITTRIBUT  VARCHAR2(3)                                                   Situação tributária            OPERACIONAL                        —
PCSYSTAXLOGALT           CODFILIAL  VARCHAR2(3)                                      Código da filial geradora do log            OPERACIONAL                        —
PCSYSTAXLOGALT          PERCICMRED NUMBER(12,4)                                         Percentual de redução do Icms            OPERACIONAL                        —
PCSYSTAXLOGALT    PERCICMSDIFERIDO NUMBER(18,4)                                           Percentual diferido do icms            OPERACIONAL                        —
PCSYSTAXLOGALT              PERICM NUMBER(18,4)                                                    Percentual do icms            OPERACIONAL                        —
PCSYSTAXLOGALT PERCICMSDESONERACAO NUMBER(18,4)                                           Percentual icms desoneração            OPERACIONAL                        —
PCSYSTAXLOGALT          PERCFUNCEP NUMBER(18,4)                                                     Percentual funcep            OPERACIONAL                        —
PCSYSTAXLOGALT         VLPAUTAICMS NUMBER(18,4)                                                      Valor Pauta ICMS            OPERACIONAL                        —
PCSYSTAXLOGALT    PERCDIFALIQUOTAS NUMBER(18,4)                                    Percentual Diferencial de aliquota            OPERACIONAL                        —
PCSYSTAXLOGALT          REDBASEIVA NUMBER(18,4)                                                      Redução base Iva            OPERACIONAL                        —
PCSYSTAXLOGALT         PERCALIQINT NUMBER(18,4)                                           Percentual aliquota interna            OPERACIONAL                        —
PCSYSTAXLOGALT            PERCFECP NUMBER(18,4)                                                       Percentual Fecp            OPERACIONAL                        —
PCSYSTAXLOGALT         PERCMVAORIG NUMBER(18,4)                                                   Percentual Mva Orig            OPERACIONAL                        —
PCSYSTAXLOGALT             PERCIVA NUMBER(18,4)                                                        Percentual Iva            OPERACIONAL                        —
PCSYSTAXLOGALT             VLPAUTA NUMBER(18,4)                                                           Valor Pauta            OPERACIONAL                        —
PCSYSTAXLOGALT   PERCIVAICMANTECIP NUMBER(18,4)                                         Percentual Iva Icm Antecipado            OPERACIONAL                        —
PCSYSTAXLOGALT    VLPAUTAICMSANTEC NUMBER(18,4)                                           Valor pauta icms antecipado            OPERACIONAL                        —
PCSYSTAXLOGALT   PERICMSANTECIPADO NUMBER(18,4)                                            Percentual icms antecipado            OPERACIONAL                        —
PCSYSTAXLOGALT     PISCOFINSRETIDO  VARCHAR2(1) Identificador do produto é retido ou não para o processo do PisCofins            OPERACIONAL                        —
PCSYSTAXLOGALT CODSITTRIBPISCOFINS  NUMBER(3,0)                    Código da situação tributária do pis e cofins. Cst            OPERACIONAL                        —
PCSYSTAXLOGALT              PERPIS NUMBER(12,4)                                                     Percentual do pis            OPERACIONAL                        —
PCSYSTAXLOGALT           PERCOFINS NUMBER(12,4)                                                  Percentual do Cofins            OPERACIONAL                        —
PCSYSTAXLOGALT              EXTIPI  VARCHAR2(6)                                                       Registro do Ipi            OPERACIONAL                        —
PCSYSTAXLOGALT             PERCIPI NUMBER(12,4)                                                     Percentual do IPI            OPERACIONAL                        —
PCSYSTAXLOGALT          VLPAUTAIPI NUMBER(18,4)                                                    Valor da Pauta IPI            OPERACIONAL                        —
PCSYSTAXLOGALT         CALCCREDIPI  VARCHAR2(1)                                                   Calcula crédito IPI            OPERACIONAL                        —
PCSYSTAXLOGALT             IDTRANS NUMBER(10,0)                          Identificação da transação do log registrado            OPERACIONAL                        —
PCSYSTAXLOGALT           MATRICULA  NUMBER(8,0)                          Identificação da matricula registrada no Log            OPERACIONAL                        —
PCSYSTAXLOGALT             MAQUINA VARCHAR2(64)         Identificação da máquina utilizada no processo de atualização            OPERACIONAL                        —
PCSYSTAXLOGALT             USUARIO VARCHAR2(64)                                    Identificação do usuário do banco.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*