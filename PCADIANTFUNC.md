# 📊 Tabela: PCADIANTFUNC

### Estrutura de Colunas e Restrições

      Tabela             Coluna  Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCADIANTFUNC    NUMADIANTAMENTO  NUMBER(10,0)                          Código chave primária de Adiantamento    CHAVE PRIMÁRIA (PK)                        —
PCADIANTFUNC   TIPOADIANTAMENTO   VARCHAR2(1)                       Tipo de Adiantamento(V=viagem, A=avulso)            OPERACIONAL                        —
PCADIANTFUNC          CODFILIAL   VARCHAR2(2)                                               Código da Filial CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCADIANTFUNC      DTSOLICITACAO          DATE                            Data da solicitação de Adiantamento            OPERACIONAL                        —
PCADIANTFUNC     DTINICIOVIAGEM          DATE                                       Data da início da viagem            OPERACIONAL                        —
PCADIANTFUNC        DTFIMVIAGEM          DATE                                          Data do fim da viagem            OPERACIONAL                        —
PCADIANTFUNC            PROJETO  VARCHAR2(50)                                           Descrição do projeto            OPERACIONAL                        —
PCADIANTFUNC    TIPOSOLICITANTE   VARCHAR2(1) Tipo Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA))            OPERACIONAL                        —
PCADIANTFUNC     CODSOLICITANTE   NUMBER(8,0)                                          Código do solicitatne            OPERACIONAL                        —
PCADIANTFUNC  VALORADIANTAMENTO  NUMBER(12,2)                                          Valor do Adiantamento            OPERACIONAL                        —
PCADIANTFUNC MOTIVOADIANTAMENTO VARCHAR2(150)                               Descrição de motivo adiantamento            OPERACIONAL                        —
PCADIANTFUNC STATUSADIANTAMENTO   VARCHAR2(1)                                         Status do adiantamento            OPERACIONAL                        —
PCADIANTFUNC   OBSADIANTAMENTO1 VARCHAR2(150)                                   Observação primero aprovador            OPERACIONAL                        —
PCADIANTFUNC   OBSADIANTAMENTO2 VARCHAR2(150)                                   Observação segundo aprovador            OPERACIONAL                        —
PCADIANTFUNC      CODAPROVADOR1   NUMBER(8,0)                                      Código primeiro aprovador            OPERACIONAL                        —
PCADIANTFUNC      CODAPROVADOR2   NUMBER(8,0)                                       Código segundo aprovador            OPERACIONAL                        —
PCADIANTFUNC   STATUSAPROVADOR1   VARCHAR2(1)                                      Status primeiro aprovador            OPERACIONAL                        —
PCADIANTFUNC   STATUSAPROVADOR2   VARCHAR2(1)                                       Status segundo aprovador            OPERACIONAL                        —
PCADIANTFUNC    DTHORAAPROVACAO          DATE                                                 Data aprovação            OPERACIONAL                        —
PCADIANTFUNC  NUMPRESTACAOCONTA  NUMBER(10,0)                         Chave extrangeira para Prestação Conta CHAVE ESTRANGEIRA (FK)           PCPRESTACAOCONTA

---
*Documentação gerada automaticamente.*