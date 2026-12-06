# 📊 Tabela: PCCONTROLENUMSERIE

### Estrutura de Colunas e Restrições

            Tabela            Coluna Tipo/Tamanho                                                                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTROLENUMSERIE          NUMSERIE VARCHAR2(30)                                                                      Indica o número de série.    CHAVE PRIMÁRIA (PK)                        —
PCCONTROLENUMSERIE           CODPROD  NUMBER(6,0)                                                                    Indica o código do produto.    CHAVE PRIMÁRIA (PK)                        —
PCCONTROLENUMSERIE       NUMTRANSENT NUMBER(10,0)                                                       Indica o número da transação de entrada.            OPERACIONAL                        —
PCCONTROLENUMSERIE           DTSAIDA         DATE                                                                        Indica a data de saída.            OPERACIONAL                        —
PCCONTROLENUMSERIE           DTDEVOL         DATE                                                                    Indica a data da devolução.            OPERACIONAL                        —
PCCONTROLENUMSERIE     NUMTRANSVENDA NUMBER(10,0)                                                         Indica o número da transação de venda.    CHAVE PRIMÁRIA (PK)                        —
PCCONTROLENUMSERIE     PRAZOGARANTIA  NUMBER(5,0)                                                          Indica o prazo de grantia do produto.            OPERACIONAL                        —
PCCONTROLENUMSERIE DTTERMINOGARANTIA         DATE                                                          Indica a data de término da garantia.            OPERACIONAL                        —
PCCONTROLENUMSERIE            NUMPED NUMBER(10,0) Campo para identificar o pedido que está vinculado a atribuição do número de série ao produto.            OPERACIONAL                        —
PCCONTROLENUMSERIE           NUMNOTA NUMBER(10,0)                                                                                 Número da Nota            OPERACIONAL                        —
PCCONTROLENUMSERIE            NUMSEQ NUMBER(20,0)                                                                              Número Sequêncial            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*