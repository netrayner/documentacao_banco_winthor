# 📊 Tabela: PCMOVBLOQUEIO

### Estrutura de Colunas e Restrições

       Tabela         Coluna Tipo/Tamanho                                                                                                    Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVBLOQUEIO   NUMTRANSACAO NUMBER(10,0)                                                                         Código de identificação do registro na tabela.    CHAVE PRIMÁRIA (PK)                        —
PCMOVBLOQUEIO          DTMOV         DATE                                                                      Data que o registro foi criado no banco de dados.            OPERACIONAL                        —
PCMOVBLOQUEIO  IDENTIFICADOR NUMBER(10,0)                              Número da transação de entrada, saída ou bônus usado para movimentar o estoque bloqueado.            OPERACIONAL                        —
PCMOVBLOQUEIO      CODFILIAL  VARCHAR2(2)                                                       Código da filial usada para movimentar o estoque na tabela PCEST    CHAVE PRIMÁRIA (PK)                        —
PCMOVBLOQUEIO        CODPROD  NUMBER(6,0)                                                     Código da produto usado para movimentar o estoque na tabela PCEST.    CHAVE PRIMÁRIA (PK)                        —
PCMOVBLOQUEIO         NUMSEQ NUMBER(20,0)                                                        Número sequencial do registro usado na movimentação do estoque.    CHAVE PRIMÁRIA (PK)                        —
PCMOVBLOQUEIO        CODOPER  VARCHAR2(2) Operação do registro. Exemplo: 'E' para entrada manual, 'S' para saída manual, 'EM' para entrada de mercadoria, etc...    CHAVE PRIMÁRIA (PK)                        —
PCMOVBLOQUEIO           QTDE NUMBER(22,8)                                                                       Quantidade movimentar o estoque na tabela PCEST.            OPERACIONAL                        —
PCMOVBLOQUEIO         MOTIVO  NUMBER(4,0)                                                           Motivo do bloqueio informado pelo usuário em algumas rotinas            OPERACIONAL                        —
PCMOVBLOQUEIO    CODFUNCLANC  NUMBER(8,0)                                                                    Código do usuário que fez o lançamento do bloqueio.            OPERACIONAL                        —
PCMOVBLOQUEIO     ROTINALANC VARCHAR2(48)                                                                     Código da rotina que fez o lançamento do bloqueio.            OPERACIONAL                        —
PCMOVBLOQUEIO        NUMLOTE VARCHAR2(15)                                                                                 Número do lote do produto movimentado.            OPERACIONAL                        —
PCMOVBLOQUEIO    CODDEPOSITO  NUMBER(6,0)                                                                              Código do depósito usado na movimentação.            OPERACIONAL                        —
PCMOVBLOQUEIO      DTESTORNO         DATE                                                    Data do estorno da operação de bloqueio do estoque na tabela PCEST.            OPERACIONAL                        —
PCMOVBLOQUEIO CODFUNCESTORNO  NUMBER(8,0)                                                                         Código do funcionário que estornou o bloqueio.            OPERACIONAL                        —
PCMOVBLOQUEIO  ROTINAESTORNO VARCHAR2(48)                                                                      Código da rotina que fez o estorno do lançamento.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*