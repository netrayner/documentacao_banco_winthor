# 📊 Tabela: PCMOVTRANSF

### Estrutura de Colunas e Restrições

     Tabela                    Coluna  Tipo/Tamanho                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVTRANSF                    CODIGO  NUMBER(10,0)                                  Código sequencial do registro    CHAVE PRIMÁRIA (PK)                        —
PCMOVTRANSF                    NUMPED  NUMBER(10,0)                                               Numero do Pedido            OPERACIONAL                        —
PCMOVTRANSF             NUMTRANSVENDA  NUMBER(10,0)                                      Numero Transação de Venda            OPERACIONAL                        —
PCMOVTRANSF               NUMTRANSENT  NUMBER(10,0)                                    Numero Transação de Entrada            OPERACIONAL                        —
PCMOVTRANSF                    NUMCAR  NUMBER(10,0)                                         Numero do Carregamento            OPERACIONAL                        —
PCMOVTRANSF            ROTINAGERADORA  VARCHAR2(48)                                                Rotina geradora            OPERACIONAL                        —
PCMOVTRANSF              ROTINAULTALT  VARCHAR2(48)                                        Rotina Ultima Alteração            OPERACIONAL                        —
PCMOVTRANSF                   CODUSUR   NUMBER(4,0)                                              Código do Usuário            OPERACIONAL                        —
PCMOVTRANSF                 CODFILIAL   VARCHAR2(2)                                               Código da Filial            OPERACIONAL                        —
PCMOVTRANSF           CODFILIALRETIRA   VARCHAR2(2)                                        Codigo da Filial Retira            OPERACIONAL                        —
PCMOVTRANSF               CODFILIALNF   VARCHAR2(2)                                            Codigo da Filial NF            OPERACIONAL                        —
PCMOVTRANSF             VERSAOSERVICO  VARCHAR2(48)                                              Versão do Serviço            OPERACIONAL                        —
PCMOVTRANSF            DTCANCELAMENTO          DATE                                           Data do Cancelamento            OPERACIONAL                        —
PCMOVTRANSF              TIPOOPERACAO VARCHAR2(100)                              Tipo da Operação de Transferência            OPERACIONAL                        —
PCMOVTRANSF              NUMTRANSACAO  NUMBER(10,0)                                            Número de Transação            OPERACIONAL                        —
PCMOVTRANSF        NUMTRANSACAOORIGEM  NUMBER(10,0)                                  Número de Transação de Origem            OPERACIONAL                        —
PCMOVTRANSF           CODFILIALORIGEM   VARCHAR2(2)                                        Código Filial de Origem            OPERACIONAL                        —
PCMOVTRANSF    NUMTRANSACAOREFERENCIA  NUMBER(10,0)                              Número de Transação de Referência            OPERACIONAL                        —
PCMOVTRANSF    TIPOOPERACAOREFERENCIA VARCHAR2(100)                                  Tipo de Operação De Refeência            OPERACIONAL                        —
PCMOVTRANSF               DTDEVOLUCAO          DATE                             Data de Devolução da Transferência            OPERACIONAL                        —
PCMOVTRANSF NUMTRANSACAOCONTRAPARTIDA  NUMBER(10,0)                 Numero Transação de Contrapartida na Devolução            OPERACIONAL                        —
PCMOVTRANSF TIPOOPERACAOCONTRAPARTIDA VARCHAR2(100)                                    Tipo Operação Contrapartida            OPERACIONAL                        —
PCMOVTRANSF NUMTRANSACAODEVOLUCAOCANC  NUMBER(10,0)                        Numero Transação de Devolução Cancelada            OPERACIONAL                        —
PCMOVTRANSF TIPOOPERACAODEVOLUCAOCANC VARCHAR2(100)                              Tipo Operação Devolução Cancelada            OPERACIONAL                        —
PCMOVTRANSF         SITUACAOGERACAONF VARCHAR2(100)                             Situação de Geração de Nota Fiscal            OPERACIONAL                        —
PCMOVTRANSF     SITUACAOPROCESSAMENTO   VARCHAR2(1)                Situação Processamento da Nota de Transferência            OPERACIONAL                        —
PCMOVTRANSF          TENTATIVAGERACAO   NUMBER(4,0)                             Nro Tentativa de Gerar Nota Fiscal            OPERACIONAL                        —
PCMOVTRANSF          TENTATIVAENTRADA   NUMBER(4,0)                              Nro Tentativa de Realizar Entrada            OPERACIONAL                        —
PCMOVTRANSF  DATAHORATENTATIVAGERACAO          DATE                Data e Hora da Última Tentativa de Gerar a Nota            OPERACIONAL                        —
PCMOVTRANSF  DATAHORATENTATIVAENTRADA          DATE          Data e Hora da Última Tentativa de Realizar a Entrada            OPERACIONAL                        —
PCMOVTRANSF    SITUACAOCANCELAMENTONF VARCHAR2(100)                              Situação Cancelamento Nota Fiscal            OPERACIONAL                        —
PCMOVTRANSF     TENTATIVACANCELAMENTO   NUMBER(4,0)                          Nro Tentativa de Cancelar Nota Fiscal            OPERACIONAL                        —
PCMOVTRANSF DATAHORATENTATIVACANCELAR          DATE                    Data e Hora da Última Tentativa de Cancelar            OPERACIONAL                        —
PCMOVTRANSF        MOTIVOCANCELAMENTO VARCHAR2(120)                                         Motivo de Cancelamento            OPERACIONAL                        —
PCMOVTRANSF     MATRICULACANCELAMENTO   NUMBER(8,0)                                 Matrículo Usuário Cancelamento            OPERACIONAL                        —
PCMOVTRANSF     DATAHORAPROCESSAMENTO          DATE                                   Data Hora Processamento Nota            OPERACIONAL                        —
PCMOVTRANSF     NUMTRANSACAOPRINCIPAL  NUMBER(10,0)         Transação Principal na Quebra de Nota de Transferência            OPERACIONAL                        —
PCMOVTRANSF     TIPOOPERACAOPRINCIPAL VARCHAR2(100) Tipo da Transação Principal na Quebra de Nota de Transferência            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*