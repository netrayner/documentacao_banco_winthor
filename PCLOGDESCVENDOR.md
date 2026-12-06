# 📊 Tabela: PCLOGDESCVENDOR

### Estrutura de Colunas e Restrições

         Tabela           Coluna  Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGDESCVENDOR           DUPLIC  NUMBER(10,0)                       Numero da nota do título            OPERACIONAL                        —
PCLOGDESCVENDOR            PREST   VARCHAR2(2)                            Prestacao do titulo            OPERACIONAL                        —
PCLOGDESCVENDOR            VALOR  NUMBER(10,2)                                Valor do titulo            OPERACIONAL                        —
PCLOGDESCVENDOR   CONTRATOVENDOR  NUMBER(10,0)          Numero do contrato de desconto/vendor            OPERACIONAL                        —
PCLOGDESCVENDOR    DTFECHAVENDOR          DATE                Data de fechamento do documento            OPERACIONAL                        —
PCLOGDESCVENDOR       OBSERVACAO VARCHAR2(300)                          Observacao adicionais            OPERACIONAL                        —
PCLOGDESCVENDOR       VLTXVENDOR  NUMBER(14,6)                        Valor da taxa de vendor            OPERACIONAL                        —
PCLOGDESCVENDOR VLCONTRATOVENDOR  NUMBER(10,2)                    Valor do contrato de vendor            OPERACIONAL                        —
PCLOGDESCVENDOR VLCUSTODOCVENDOR  NUMBER(10,2)                    Valor de custo do documento            OPERACIONAL                        —
PCLOGDESCVENDOR   CODBANCOVENDOR   NUMBER(4,0)                      Codigo do banco de vendor            OPERACIONAL                        —
PCLOGDESCVENDOR         DTCANCEL          DATE              Data de cancelamento do documento            OPERACIONAL                        —
PCLOGDESCVENDOR    CODFUNCCANCEL   NUMBER(8,0) Codigo do funcionario que cancelou o documento            OPERACIONAL                        —
PCLOGDESCVENDOR   NUMTRANSVENDOR   NUMBER(8,0)               Numero de transacao do documento            OPERACIONAL                        —
PCLOGDESCVENDOR    NUMTRANSVENDA  NUMBER(10,0)         Numero de transacao de venda do titulo            OPERACIONAL                        —
PCLOGDESCVENDOR        CODFILIAL   VARCHAR2(2)                     Codigo da filial do titulo            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*