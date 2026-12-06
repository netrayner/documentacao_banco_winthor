# 📊 Tabela: PCCIAPITEM

### Estrutura de Colunas e Restrições

    Tabela         Coluna Tipo/Tamanho                                                                                                                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCIAPITEM        CODITEM NUMBER(10,0)                                                                                                                                              Código do item de apuração.    CHAVE PRIMÁRIA (PK)                        —
PCCIAPITEM      CODFILIAL  VARCHAR2(2)                                                                                                                                             Cód. filial do item apurado.            OPERACIONAL                        —
PCCIAPITEM            MES  NUMBER(2,0)                                                                                                                                                            Mês apuração.            OPERACIONAL                        —
PCCIAPITEM            ANO  NUMBER(4,0)                                                                                                                                                            Ano apuração.            OPERACIONAL                        —
PCCIAPITEM        CODPROD  NUMBER(6,0)                                                                                                                                                       Código do produto.            OPERACIONAL                        —
PCCIAPITEM    NUMTRANSENT NUMBER(10,0)                                                                                                                                          Numero de transação de entrada.            OPERACIONAL                        —
PCCIAPITEM  NUMTRANSVENDA NUMBER(10,0)                                                                                                                                            Numero de transação de saida.            OPERACIONAL                        —
PCCIAPITEM          FATOR VARCHAR2(10)                                                                                                                                                      Fator de aplicação.            OPERACIONAL                        —
PCCIAPITEM      VLCREDITO NUMBER(18,2)                                                                                                                                           Valor base do credito do CIAP.            OPERACIONAL                        —
PCCIAPITEM  VLBASECREDITO NUMBER(18,2)                                                                                                                                                   Valor Credito do CIAP.            OPERACIONAL                        —
PCCIAPITEM        APURADO  VARCHAR2(1)                                                                                                                                         Indica se o item ja foi apurado.            OPERACIONAL                        —
PCCIAPITEM       CODSALDO  NUMBER(6,0)                                                                                                                                       Código do saldo inivial vinculado.            OPERACIONAL                        —
PCCIAPITEM   NUMTRANSACAO NUMBER(18,6)                                                                                                                                  Numero da Transação de Entrada ou Saída            OPERACIONAL                        —
PCCIAPITEM  TIPOTRANSACAO  VARCHAR2(2)                                                                                                                                   Tipo da Transação do Ativo Imobilizado            OPERACIONAL                        —
PCCIAPITEM DATAINICIOCIAP         DATE                                                                                                                                        Data de Início do cálculo do CIAP            OPERACIONAL                        —
PCCIAPITEM  DATAFINALCIAP         DATE                                                                                                                                            Data Final do Cálculo do CIAP            OPERACIONAL                        —
PCCIAPITEM      DATABAIXA         DATE                                                                                                                                                          Data Baixa CIAP            OPERACIONAL                        —
PCCIAPITEM     CODPRODSEQ VARCHAR2(17) Esta coluna diferencia um produto que recebeu mais de uma entrada em uma mesma transação, quando esse campo estiver preenchido o  ITEMDUPLICADO deve estar com o valor S            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*