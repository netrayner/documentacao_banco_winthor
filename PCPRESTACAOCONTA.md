# 📊 Tabela: PCPRESTACAOCONTA

### Estrutura de Colunas e Restrições

          Tabela                 Coluna  Tipo/Tamanho                                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPRESTACAOCONTA      NUMPRESTACAOCONTA  NUMBER(10,0)                                Código Chave Primária da Prestação    CHAVE PRIMÁRIA (PK)                        —
PCPRESTACAOCONTA     TIPOPRESTACAOCONTA   VARCHAR2(1)                                 Tipo de Conta(V=viagem, A=avulsa)            OPERACIONAL                        —
PCPRESTACAOCONTA              CODFILIAL   VARCHAR2(2)                                     Chave Extrangeira para filial CHAVE ESTRANGEIRA (FK)                   PCFILIAL
PCPRESTACAOCONTA DTINICIOPRESTACAOCONTA          DATE                                          Data início da Prestação            OPERACIONAL                        —
PCPRESTACAOCONTA    DTFIMPRESTACAOCONTA          DATE                                           Data Final da Prestação            OPERACIONAL                        —
PCPRESTACAOCONTA                PROJETO  VARCHAR2(50)                                              Descrição do Projeto            OPERACIONAL                        —
PCPRESTACAOCONTA        TIPOSOLICITANTE   VARCHAR2(1) Tipo de Solicitante (F=funcionário, M=Motorista, V=Vendedor(RCA))            OPERACIONAL                        —
PCPRESTACAOCONTA         CODSOLICITANTE   NUMBER(8,0)                                             Código do Solicitante            OPERACIONAL                        —
PCPRESTACAOCONTA   MOTIVOPRESTACAOCONTA VARCHAR2(150)                                  Descrição do Motivo da Prestação            OPERACIONAL                        —
PCPRESTACAOCONTA   STATUSPRESTACAOCONTA   VARCHAR2(2)                                      Status da Prestação de Conta            OPERACIONAL                        —
PCPRESTACAOCONTA        DTHORAAPROVACAO          DATE                                    Data de aprovação da Prestação            OPERACIONAL                        —
PCPRESTACAOCONTA          DTSOLICITACAO          DATE                                  Data de solicitação da Prestação            OPERACIONAL                        —
PCPRESTACAOCONTA      BLOQUEIOFORAPRAZO   VARCHAR2(1)                                            Bloqueio Fora do prazo            OPERACIONAL                        —
PCPRESTACAOCONTA     CODUSUARIOINCLUSAO   NUMBER(8,0)                                     Código do usuário de inclusão            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*