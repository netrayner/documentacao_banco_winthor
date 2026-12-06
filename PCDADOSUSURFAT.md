# 📊 Tabela: PCDADOSUSURFAT

### Estrutura de Colunas e Restrições

        Tabela                   Coluna Tipo/Tamanho                                                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCDADOSUSURFAT                   NUMDOC NUMBER(10,0)                                                             Número do Documento    CHAVE PRIMÁRIA (PK)                        —
PCDADOSUSURFAT                  TIPODOC  VARCHAR2(1)                                                               Tipo do Documento    CHAVE PRIMÁRIA (PK)                        —
PCDADOSUSURFAT             CODMOTORISTA NUMBER(10,0)                                                             Código do Motorista            OPERACIONAL                        —
PCDADOSUSURFAT               CODVEICULO NUMBER(10,0)                                                               Código do Veículo            OPERACIONAL                        —
PCDADOSUSURFAT                   CODCOB  VARCHAR2(4)                                                              Código de Cobrança            OPERACIONAL                        —
PCDADOSUSURFAT                CODTRANSP NUMBER(10,0)                                                        Código da Transportadora            OPERACIONAL                        —
PCDADOSUSURFAT      CODTRANSPREDESPACHO NUMBER(10,0)                                            Código da Transportadora de Despacho            OPERACIONAL                        —
PCDADOSUSURFAT            CODCONFERENTE NUMBER(10,0)                                                            Código do Conferente            OPERACIONAL                        —
PCDADOSUSURFAT                GERARVALE  VARCHAR2(1)                                           Se é para gerar vale, 'S', Se não 'N'            OPERACIONAL                        —
PCDADOSUSURFAT                 PERCVALE  NUMBER(5,2)                                                 Percentual do Vale do Motorista            OPERACIONAL                        —
PCDADOSUSURFAT              CODHISTVALE NUMBER(10,0)                                        Código do Histórico do Vale do Motorista            OPERACIONAL                        —
PCDADOSUSURFAT             NUMCAIXAVALE NUMBER(10,0)                                            Número do Caixa do Vale do Motorista            OPERACIONAL                        —
PCDADOSUSURFAT          GERARNFTRANSFST  VARCHAR2(1)                  Se for gerar Nota fiscal de transferencia ST, 'S'. Se não, 'N'            OPERACIONAL                        —
PCDADOSUSURFAT     FRETEDESPACHOVIRTUAL  VARCHAR2(1)                      Se tiver frete Despacho da Filial Virtual, 'S'. Se não 'N'            OPERACIONAL                        —
PCDADOSUSURFAT   FRETEREDESPACHOVIRTUAL  VARCHAR2(1)                   Se tiver Frete Redespacho da Filial Virtual, 'S'. Se não, 'N'            OPERACIONAL                        —
PCDADOSUSURFAT   CODTRANSPFILIALVIRTUAL NUMBER(10,0)                                      Código da Transportadora da Filial Virtual            OPERACIONAL                        —
PCDADOSUSURFAT  CODVEICULOFILIALVIRTUAL NUMBER(10,0)                                             Código do Veículo da Filial Virtual            OPERACIONAL                        —
PCDADOSUSURFAT               CODCARRETA NUMBER(10,0)                                                               Código da Carreta            OPERACIONAL                        —
PCDADOSUSURFAT CODCARRETA2FILIALVIRTUAL NUMBER(22,0)                                              Código da Carreta 2 Filial Virtual            OPERACIONAL                        —
PCDADOSUSURFAT CODCARRETA1FILIALVIRTUAL NUMBER(22,0)                                              Código da Carreta 1 Filial Virtual            OPERACIONAL                        —
PCDADOSUSURFAT              DATAENTREGA         DATE                                                                 Data da Entrega            OPERACIONAL                        —
PCDADOSUSURFAT       MATRICULAFATURISTA NUMBER(22,0)                                                          Matricula do Faturista            OPERACIONAL                        —
PCDADOSUSURFAT                DATASAIDA         DATE                                                                   Data de Saida            OPERACIONAL                        —
PCDADOSUSURFAT     PODEFATURARAUTOMATIC  VARCHAR2(1) Faturar carregamento/pedido automaticamento ao fim do processo de transferência            OPERACIONAL                        —
PCDADOSUSURFAT            CODCOBVIRTUAL  VARCHAR2(4)                                        Código de Cobrança Transferência Virtual            OPERACIONAL                        —
PCDADOSUSURFAT      SITUACAOFATURAMENTO NUMBER(10,0)                                        Situação do Processamento de Faturamento            OPERACIONAL                        —
PCDADOSUSURFAT    DATAHORAPROCESSAMENTO         DATE                                             Data e Hora Do Último Processamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*