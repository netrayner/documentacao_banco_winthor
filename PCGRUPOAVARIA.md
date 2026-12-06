# 📊 Tabela: PCGRUPOAVARIA

### Estrutura de Colunas e Restrições

       Tabela          Coluna Tipo/Tamanho                                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCGRUPOAVARIA        CODGRUPO  NUMBER(6,0)                                                  Cód. Grupo avaria.            OPERACIONAL                        —
PCGRUPOAVARIA          NUMPED NUMBER(10,0)                                                    Numero do pedido            OPERACIONAL                        —
PCGRUPOAVARIA         NUMLOTE VARCHAR2(40)                                                      Numero do lote            OPERACIONAL                        —
PCGRUPOAVARIA              QT NUMBER(20,6)                                                        Qt. Avariado            OPERACIONAL                        —
PCGRUPOAVARIA        NUMVERBA  NUMBER(6,0)                                                     Numero da verba            OPERACIONAL                        —
PCGRUPOAVARIA         CODPROD  NUMBER(6,0)                                                     Cód. Do produto            OPERACIONAL                        —
PCGRUPOAVARIA       CODFILIAL  VARCHAR2(2)                                                         Cód. Filial            OPERACIONAL                        —
PCGRUPOAVARIA    VALORDOGRUPO NUMBER(16,3)                                                      Valor do grupo            OPERACIONAL                        —
PCGRUPOAVARIA       CODFORNEC  NUMBER(6,0)                                                  Cód. Do fornecedor            OPERACIONAL                        —
PCGRUPOAVARIA   CODTIPOAVARIA  NUMBER(2,0)                                             Cód. Do tipo de avaria.            OPERACIONAL                        —
PCGRUPOAVARIA      TIPOAVARIA VARCHAR2(40)                                                    Des. Tipo avaria            OPERACIONAL                        —
PCGRUPOAVARIA          STATUS  VARCHAR2(1)                                                     Status do grupo            OPERACIONAL                        —
PCGRUPOAVARIA         EMITENF  VARCHAR2(1)                                   Valida se o grupo emite ou não nf            OPERACIONAL                        —
PCGRUPOAVARIA       DATAGRUPO         DATE                                            Data de geração do Grupo            OPERACIONAL                        —
PCGRUPOAVARIA  DATABAIXAGRUPO         DATE                                              Data de baixa do Grupo            OPERACIONAL                        —
PCGRUPOAVARIA    CODPRODTROCA  NUMBER(6,0)                                                  Produto para troca            OPERACIONAL                        —
PCGRUPOAVARIA       NUMSEQPED  NUMBER(6,0)                                                 Sequencia do pedido            OPERACIONAL                        —
PCGRUPOAVARIA      QTORIGINAL NUMBER(20,6)                                             Qtde. original do grupo            OPERACIONAL                        —
PCGRUPOAVARIA         VLVERBA NUMBER(16,3)                                                Vlr. Verba associada            OPERACIONAL                        —
PCGRUPOAVARIA   CODUSUARIOGER  NUMBER(8,0)                                 Código do usuario gerador do grupo.            OPERACIONAL                        —
PCGRUPOAVARIA CODMOTIVOAVARIA  NUMBER(4,0) Código de motivo o qual os produtos do grupo estão sendo avariados.            OPERACIONAL                        —
PCGRUPOAVARIA       CODAVARIA  NUMBER(8,0)                                         Código da entrada de avaria            OPERACIONAL                        —
PCGRUPOAVARIA     NUMTRANSENT NUMBER(20,0)                      Número de transação da Nota Fiscal de Entrada.            OPERACIONAL                        —
PCGRUPOAVARIA     CODDEPOSITO NUMBER(10,0)                                                  Código do Depósito            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*