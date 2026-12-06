# 📊 Tabela: PCVINCULOSERVICOIMOBILIZADO

### Estrutura de Colunas e Restrições

                     Tabela             Coluna Tipo/Tamanho                                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCVINCULOSERVICOIMOBILIZADO          CODFILIAL  VARCHAR2(2)                                                           Código da filial da operação.            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO          CODFORNEC  NUMBER(6,0)                                                       Código do fornecedor da operação.            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO  CODLOCALIZACAOBEM  NUMBER(6,0)                                                           Código de localização do bem.            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO     CODPRODIMOBPRI  NUMBER(6,0)                                                 Código do produto imobilizado principal            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO  CODRESPONSAVELBEM  NUMBER(8,0)                                                               Código responsável do bem            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO          DTENTRADA         DATE                                                                         Data da Entrada            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO           DTCANCEL         DATE                                                                    Data de Cancelamento            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO            NUMNOTA NUMBER(10,0)                                                                          Número da Nota            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO       NUMTRANSACAO NUMBER(10,0)                                                                     Número da transação            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO      TIPOTRANSACAO  VARCHAR2(2)                                                                       Tipo da Transação            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO            CODPROD  NUMBER(6,0)      Código do produto, neste caso, pode ser considerado também como código do serviço.            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO           DESCPROD VARCHAR2(45) Descrição do produto, neste caso, poe ser considerado também como descrição do serviço.            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO          VLSERVICO NUMBER(22,2)                                                                        Valor do serviço            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO      PERCVINCULADO NUMBER(12,4)                                                                    Percentual vinculado            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO             CODBEM  NUMBER(6,0)                                                                           Código do Bem            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO            DESCBEM VARCHAR2(45)                                                                        Descrição do Bem            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO          SEQUENCIA NUMBER(10,0)                                                                        Sequencia do bem            OPERACIONAL                        —
PCVINCULOSERVICOIMOBILIZADO VLSERVICOUTILIZADO NUMBER(22,2)                                                      Valor do serviço que foi útilizado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*