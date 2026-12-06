# 📊 Tabela: PCBENSSUSPENSOS

### Estrutura de Colunas e Restrições

         Tabela              Coluna  Tipo/Tamanho                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCBENSSUSPENSOS        CODSUSPENSAO   NUMBER(6,0)                                                Indica o código da suspensão.    CHAVE PRIMÁRIA (PK)                        —
PCBENSSUSPENSOS           CODFILIAL   VARCHAR2(2)                                                   Indica o codigo da filial.            OPERACIONAL                        —
PCBENSSUSPENSOS        NUMTRANSACAO  NUMBER(10,0)                                                Indica o numero da transação.            OPERACIONAL                        —
PCBENSSUSPENSOS       TIPOTRANSACAO   VARCHAR2(2)                                                  Indica o tipo da transação.            OPERACIONAL                        —
PCBENSSUSPENSOS             CODPROD   NUMBER(6,0)                                                      Indica o codigo do bem.            OPERACIONAL                        —
PCBENSSUSPENSOS       TIPOSUSPENSAO   VARCHAR2(2)                                      Indica qual o tipo da suspensão do bem.            OPERACIONAL                        —
PCBENSSUSPENSOS         DATAINICIAL          DATE                                                       Indica a data inicial.            OPERACIONAL                        —
PCBENSSUSPENSOS           DATAFINAL          DATE                                                         Indica a data final.            OPERACIONAL                        —
PCBENSSUSPENSOS GERADOPORMANUTENCAO   VARCHAR2(1)                                     Suspensão gerada por manutenção de bens.            OPERACIONAL                        —
PCBENSSUSPENSOS SEQBENSPATRIMONIAIS  NUMBER(10,0)                                            Sequência do bem individualizado.            OPERACIONAL                        —
PCBENSSUSPENSOS        ROTINAINSERT VARCHAR2(100)                 Registra o código de rotina e versão que inseriu o registro.            OPERACIONAL                        —
PCBENSSUSPENSOS        ROTINAUPDATE VARCHAR2(100) Registra o código de rotina e versão que fez a ultima alteração no registro.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*