# 📊 Tabela: PCLOGINTEGRACAOWMS

### Estrutura de Colunas e Restrições

            Tabela         Coluna  Tipo/Tamanho                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGINTEGRACAOWMS           DATA          DATE                                   Data e hora de integração.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS     INTEGRACAO   NUMBER(4,0)                                        Integração efetuada..            OPERACIONAL                        —
PCLOGINTEGRACAOWMS      MATRICULA   NUMBER(8,0)                          Matricula que efetuou a integração.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS      CODFILIAL   VARCHAR2(2)                   Código da Filial que efetuou a integração.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS      NUMPEDIDO  NUMBER(10,0)                                  Número do pedido integrado.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS   NUMNOTASAIDA  NUMBER(10,0)                                     Nota de saída integrada.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS NUMNOTAENTRADA  NUMBER(10,0)                                   Nota de entrada integrada.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS         STATUS  VARCHAR2(50)                                        Status da integração.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS     COMENTARIO VARCHAR2(500)                                    Comentário da integração.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS  PROCESSAMENTO  VARCHAR2(20) Tipo de processamento da integração: Exportação, Importação.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS  CODINTEGRACAO  NUMBER(10,0)                            Sequência da integração numérica.            OPERACIONAL                        —
PCLOGINTEGRACAOWMS        CODPROD   NUMBER(6,0)                  Código do produto na integração do produto.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*