# 📊 Tabela: PCINTEGRACAOWMSSAAS

### Estrutura de Colunas e Restrições

             Tabela                   Coluna  Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCINTEGRACAOWMSSAAS                CODFILIAL   VARCHAR2(2)                                             Código da filial            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS            NUMDOCWINTHOR  NUMBER(14,0)                              Número do documento do winthor             OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           TIPODOCWINTHOR  VARCHAR2(20)                                 Tipo de documento do winthor            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS                   NUMCAR   NUMBER(8,0)                                       Numero de carregamento            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS            NUMDOCWMSSAAS  NUMBER(14,0)                        Número de documento integrado no Saas            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS         DTFILAINTEGRACAO          DATE            Data que o documento foi disponibilizado na fila.            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS             DTINTEGRACAO          DATE                               Data de integração no WMS Saas            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           DATADOCWINTHOR          DATE                                 Data do documento no winthor            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           DTFIMSEPARACAO          DATE                                     Data do fim da separação            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           DTCANCELAMENTO          DATE                           Data do cancelamento da integração            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS       LIBERADOINTEGRACAO   VARCHAR2(2)                                      Librado para integração            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           TIPOINTEGRACAO  VARCHAR2(20)                                           Tipo de integração            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS                   CODCLI  NUMBER(12,0)                                            Código do cliente            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS                DTENTREGA          DATE                                 Data da entrega do documento            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS                      OBS VARCHAR2(500)                                         Observação do pedido            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS           TIPOGERACAODOC  VARCHAR2(20) Tipo de geração do documente (COMPLETO, FRACIONADO ou CAIXA)            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS                TOTVOLUME  NUMBER(18,6)                                   Total de volumes separados            OPERACIONAL                        —
PCINTEGRACAOWMSSAAS FATURAMENTOCONFIRMADOWMS   VARCHAR2(2)          Indica se o documento teve o faturamento confirmado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*