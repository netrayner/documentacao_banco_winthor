# 📊 Tabela: PCAPURACAMPANHA

### Estrutura de Colunas e Restrições

         Tabela          Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPURACAMPANHA       CODFILIAL  VARCHAR2(2)                              Código da filial.            OPERACIONAL                        —
PCAPURACAMPANHA        DTINICIO         DATE                    Data de início de vigência.            OPERACIONAL                        —
PCAPURACAMPANHA           DTFIM         DATE                        Data final de vigência.            OPERACIONAL                        —
PCAPURACAMPANHA   CODSUPERVISOR  NUMBER(4,0)                          Código do supervisor.            OPERACIONAL                        —
PCAPURACAMPANHA         CODUSUR  NUMBER(4,0)                                 Código de RCA.            OPERACIONAL                        —
PCAPURACAMPANHA        TIPOMETA  VARCHAR2(2)                                  Tipo de meta.            OPERACIONAL                        —
PCAPURACAMPANHA          COLUNA VARCHAR2(32)                    Nome da coluna de critério.            OPERACIONAL                        —
PCAPURACAMPANHA          CODIGO  NUMBER(8,0)                      Código do item analisado.            OPERACIONAL                        —
PCAPURACAMPANHA      TIPOPREMIO  VARCHAR2(2)                             Tipo de premiação.            OPERACIONAL                        —
PCAPURACAMPANHA        PREVISTO NUMBER(20,8)                      Valor previsto para meta.            OPERACIONAL                        —
PCAPURACAMPANHA       REALIZADO NUMBER(20,8)                      Valor realizado pelo RCA.            OPERACIONAL                        —
PCAPURACAMPANHA          PREMIO NUMBER(14,2)                               Valor do Prêmio.            OPERACIONAL                        —
PCAPURACAMPANHA      VALEGERADO  VARCHAR2(1)                     Indica se foi gerado vale.            OPERACIONAL                        —
PCAPURACAMPANHA          NUMDOC NUMBER(12,0)                   Número do documento de vale.            OPERACIONAL                        —
PCAPURACAMPANHA    DATAAPURACAO         DATE                  Data de apuração da campanha.            OPERACIONAL                        —
PCAPURACAMPANHA CODFUNCAPURACAO  NUMBER(8,0) Código do funcionário que realizou a apuração.            OPERACIONAL                        —
PCAPURACAMPANHA         CODIGO2  NUMBER(8,0)                    Código do item 2 analisado.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*