# 📊 Tabela: PCCIDADE

### Estrutura de Colunas e Restrições

  Tabela             Coluna Tipo/Tamanho                                                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCIDADE          CODCIDADE  NUMBER(6,0)                                                                              Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCCIDADE         NOMECIDADE VARCHAR2(80)                                                                              Sem descrição            OPERACIONAL                        —
PCCIDADE            CODIBGE NUMBER(10,0)                                                                              Sem descrição            OPERACIONAL                        —
PCCIDADE                 UF  VARCHAR2(2)                                                                              Sem descrição            OPERACIONAL                        —
PCCIDADE          POPULACAO  NUMBER(8,0)                                         Indica o numero de habitantes da cidade.            OPERACIONAL                        —
PCCIDADE     CODMUNESTADUAL  NUMBER(8,0)                                          Indica o código do município no estado.            OPERACIONAL                        —
PCCIDADE UTILIZAFRETETRANSP  VARCHAR2(1) Identifica se irá utilizar o o processo de frete de transportadora para a cidade            OPERACIONAL                        —
PCCIDADE        CODMUNSIAFI NUMBER(10,0)                                                           Código Municipio SIAFI            OPERACIONAL                        —
PCCIDADE           LATITUDE VARCHAR2(20)                                                    Latitude geografica da cidade            OPERACIONAL                        —
PCCIDADE          LONGITUDE VARCHAR2(20)                                                   Longitude geografica da cidade            OPERACIONAL                        —
PCCIDADE         DTMXSALTER         DATE                                                                              Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*