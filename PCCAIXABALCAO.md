# 📊 Tabela: PCCAIXABALCAO

### Estrutura de Colunas e Restrições

       Tabela          Coluna   Tipo/Tamanho                                        Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCAIXABALCAO          NUMSEQ   NUMBER(12,0)          Número sequencial dos registros, chave da tabela.    CHAVE PRIMÁRIA (PK)                        —
PCCAIXABALCAO       CODFILIAL    VARCHAR2(2)                                          Código da filial.            OPERACIONAL                        —
PCCAIXABALCAO         DTFECHA           DATE                                        Data do fechamento.            OPERACIONAL                        —
PCCAIXABALCAO       DTINICIAL           DATE                                   Data inicial do período.            OPERACIONAL                        —
PCCAIXABALCAO         DTFINAL           DATE                                     Data final do período.            OPERACIONAL                        —
PCCAIXABALCAO CODFUNCCHECKOUT    NUMBER(8,0)             Código do funcionário do checkout (se houver).            OPERACIONAL                        —
PCCAIXABALCAO     NUMCHECKOUT    NUMBER(8,0)                            Número do checkout (se houver).            OPERACIONAL                        —
PCCAIXABALCAO         CODFUNC    NUMBER(8,0)            Código do funcionário que efetuou o fechamento.            OPERACIONAL                        —
PCCAIXABALCAO       CODROTINA    NUMBER(6,0)                                          Código da rotina.            OPERACIONAL                        —
PCCAIXABALCAO     CODCOBBANCO    VARCHAR2(4)                              Código do caixa (tesouraria).            OPERACIONAL                        —
PCCAIXABALCAO   FAIXANUMTRANS VARCHAR2(2000) Faixa de números de transação da tesouraria do fechamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*