# 📊 Tabela: PCAPURACAOICMSPARTILHA

### Estrutura de Colunas e Restrições

                Tabela                  Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCAPURACAOICMSPARTILHA               CODFILIAL  VARCHAR2(2)                                        Código da Filial da apuração    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMSPARTILHA                 DATAINI         DATE                            Data Inicial do período, conforme rotina    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMSPARTILHA                 DATAFIM         DATE                              Data Final do período, conforme rotina    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMSPARTILHA              UFORIGDEST  VARCHAR2(2)                                                   UF Origem/Destino    CHAVE PRIMÁRIA (PK)                        —
PCAPURACAOICMSPARTILHA         INDMOVIMENTACAO       NUMBER      Indicador de Movimentação (0 = Sem operação/ 1 = Com operação)            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA       SALDOCREDANTDIFAL NUMBER(22,6)          Saldo credor anterior referente ao diferencial de aliquota            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA       VLTOTDEBITOSDIFAL NUMBER(22,6)                                    Valor total dos debitos do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA           VLOUTDEBDIFAL NUMBER(22,6)                                    Valor de outros debitos do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA             VLTOTDEBFCP NUMBER(22,6)      Valor total do debitos por Saida de Fundo de Combate a Pobreza            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA          VLTOTCREDDIFAL NUMBER(22,6)                                   Valor total dos Creditos do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA            VLTOTCREDFCP NUMBER(22,6) Valor total dos creditos por entradas de Fundo de Combate a Pobreza            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA          VLOUTCREDDIFAL NUMBER(22,6)                                   Valor de outros creditos do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA        VLSLDDEVANTDIFAL NUMBER(22,6)                                        Saldo devedor antes do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA              VLDEDDIFAL NUMBER(22,6)                          Valor a ser deduzido por apuração do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA              VLRECDIFAL NUMBER(22,6)                              Valor recolhido ou a recolher do Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA    VLSLDCREDTRANSPORTAR NUMBER(22,6)     Valor a transportar para o periodo posterior referente ao Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA             DEBESPDIFAL NUMBER(22,6)                Débitos especiais feitos extra apuração para o Difal            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA         SALDOCREDANTFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA         VLTOTDEBITOSFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA             VLOUTDEBFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA          VLSLDDEVANTFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA                VLDEDFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA                VLRECFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA VLSLDCREDTRANSPORTARFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA               DEBESPFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —
PCAPURACAOICMSPARTILHA            VLOUTCREDFCP NUMBER(22,6)                                                                 Sem descrição            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*