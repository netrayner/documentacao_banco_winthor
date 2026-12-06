# 📊 Tabela: PCRECARGACEL

### Estrutura de Colunas e Restrições

      Tabela             Coluna Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCRECARGACEL               DATA         DATE                                 Data da recarga.            OPERACIONAL                        —
PCRECARGACEL          CODFUNCCX  NUMBER(8,0)                     Código Funcionário do Caixa.            OPERACIONAL                        —
PCRECARGACEL           NUMCAIXA  NUMBER(4,0)                                 Número do Caixa.    CHAVE PRIMÁRIA (PK)                        —
PCRECARGACEL      NUMSERIEEQUIP VARCHAR2(30)                          Número de Série do ECF.            OPERACIONAL                        —
PCRECARGACEL           NUMCUPOM NUMBER(10,0)      Número do comprovante gerencial de recarga.            OPERACIONAL                        —
PCRECARGACEL                NSU  NUMBER(6,0) Número Sequencial Único da Transação de Recarga.            OPERACIONAL                        —
PCRECARGACEL          OPERADORA VARCHAR2(15)                 Operadora de Recarga de Celular.            OPERACIONAL                        —
PCRECARGACEL              VALOR NUMBER(12,2)                                Valor da Recarga.            OPERACIONAL                        —
PCRECARGACEL          NUMPEDECF NUMBER(10,0)                       Número do Pedido do Caixa.    CHAVE PRIMÁRIA (PK)                        —
PCRECARGACEL      NUMTRANSVENDA NUMBER(10,0)                    Número da Transação de Venda.            OPERACIONAL                        —
PCRECARGACEL          EXPORTADO  VARCHAR2(1)                        Exportação para Servidor.            OPERACIONAL                        —
PCRECARGACEL       DTEXPORTACAO         DATE              Data de Exportação para o Servidor.            OPERACIONAL                        —
PCRECARGACEL          CODFILIAL  VARCHAR2(2)                       Indica o código da filial.            OPERACIONAL                        —
PCRECARGACEL             RECNUM  NUMBER(8,0)    Código de reçacionamento com a tabela PCLANC.            OPERACIONAL                        —
PCRECARGACEL  CODOPERRECARGACEL NUMBER(14,0)         Filial/Regional da operadora de celular.            OPERACIONAL                        —
PCRECARGACEL       TIPOOPERACAO  VARCHAR2(1)                                 Tipo de operação            OPERACIONAL                        —
PCRECARGACEL         INFPRODUTO VARCHAR2(40)                            Informação do produto            OPERACIONAL                        —
PCRECARGACEL NUMFECHAMENTOMOVCX NUMBER(10,0)                             Numero de fechamento            OPERACIONAL                        —
PCRECARGACEL      DTMOVIMENTOCX         DATE                               Data de fechamento            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*