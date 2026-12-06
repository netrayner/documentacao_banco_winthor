# 📊 Tabela: PCMOVCRCAIXA

### Estrutura de Colunas e Restrições

      Tabela       Coluna Tipo/Tamanho                                 Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVCRCAIXA     NUMTRANS  NUMBER(8,0) Armazena código do banco o qual caixa foi acertado.            OPERACIONAL                        —
PCMOVCRCAIXA     CODCONTA NUMBER(10,0)           Indica o código conta receita ou despesa.            OPERACIONAL                        —
PCMOVCRCAIXA       NUMDOC NUMBER(10,0)                       Indica o número do documento.            OPERACIONAL                        —
PCMOVCRCAIXA       SEQDOC  VARCHAR2(8)                    Indica o sequência do documento.            OPERACIONAL                        —
PCMOVCRCAIXA       CODCOB  VARCHAR2(4)                           Indica o código cobrança.            OPERACIONAL                        —
PCMOVCRCAIXA TIPOPARCEIRO  VARCHAR2(2)                          Indica o tipo do parceiro.            OPERACIONAL                        —
PCMOVCRCAIXA  CODPARCEIRO  NUMBER(6,0)                        Indica o código do parceiro.            OPERACIONAL                        —
PCMOVCRCAIXA       DTVENC         DATE                        Indica o data de vencimento.            OPERACIONAL                        —
PCMOVCRCAIXA        VALOR NUMBER(18,6)                           Indica o valor documento.            OPERACIONAL                        —
PCMOVCRCAIXA        VPAGO NUMBER(18,6)                                Indica o valor pago.            OPERACIONAL                        —
PCMOVCRCAIXA    CODFILIAL  VARCHAR2(2)                          Indica o código da filial.            OPERACIONAL                        —
PCMOVCRCAIXA     OPERACAO VARCHAR2(20)                          Indica o tipo de operação.            OPERACIONAL                        —
PCMOVCRCAIXA      CODFUNC  NUMBER(6,0) Indica o código funcionário responsável pelo caixa.            OPERACIONAL                        —
PCMOVCRCAIXA       TXPERM NUMBER(18,6)                           Indica o valor dos juros.            OPERACIONAL                        —
PCMOVCRCAIXA    VALORDESC NUMBER(18,6)                         Indica o valor do desconto.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*