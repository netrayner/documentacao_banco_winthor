# 📊 Tabela: PCTIPOORDEMSERVICO

### Estrutura de Colunas e Restrições

            Tabela                  Coluna Tipo/Tamanho                                                                                  Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCTIPOORDEMSERVICO                 CODTIPO  NUMBER(6,0)                                                         Indica o código do típo da ordem de serviço.    CHAVE PRIMÁRIA (PK)                        —
PCTIPOORDEMSERVICO               DESCRICAO VARCHAR2(40)                                                              Indica a descrição da ordem de serviço.            OPERACIONAL                        —
PCTIPOORDEMSERVICO GERARCONTRECEBERSERVICO  VARCHAR2(1)                                                           Gerar contas a receber Serviços prestados.            OPERACIONAL                        —
PCTIPOORDEMSERVICO GERARCONTRECEBERPRODUTO  VARCHAR2(1)                                                          Gerar contas a receber produtos utilizados.            OPERACIONAL                        —
PCTIPOORDEMSERVICO     PARTICIPANTECLIENTE  VARCHAR2(1)                                                                                Participante cliente.            OPERACIONAL                        —
PCTIPOORDEMSERVICO         PARTICIPANTERCA  VARCHAR2(1)                                                                                    Participante RCA.            OPERACIONAL                        —
PCTIPOORDEMSERVICO  PARTICIPANTESUPERVISOR  VARCHAR2(1)                                                                             Participante supervisor.            OPERACIONAL                        —
PCTIPOORDEMSERVICO              OSCOMODATO  VARCHAR2(1)                        Campo para definir se o tipo de serviço é de uma ordem de serviço de comodato            OPERACIONAL                        —
PCTIPOORDEMSERVICO      PERMITEFATOSABERTA  VARCHAR2(1)         Campo para definir se é permitido Faturar Ordens de serviços que estão com o status ¿Aberta¿            OPERACIONAL                        —
PCTIPOORDEMSERVICO      GERAREMESSCOMODATO  VARCHAR2(1) Campo para definir que ao faturar a Ordem de serviço deve ser gerada uma nota de remessa de comodato            OPERACIONAL                        —
PCTIPOORDEMSERVICO          ALTERASTATUSOS  VARCHAR2(1)                                                Alterar automaticamente o status da OS no faturamento            OPERACIONAL                        —
PCTIPOORDEMSERVICO        PARTICIPANTEFUNC  VARCHAR2(1)                                                                          Participante de funcionario            OPERACIONAL                        —
PCTIPOORDEMSERVICO            GERARNOTATV1  VARCHAR2(1)                                                                                Gerar nota fiscal TV1            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*