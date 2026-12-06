# 📊 Tabela: PCFINANC

### Estrutura de Colunas e Restrições

  Tabela                       Coluna   Tipo/Tamanho                                                      Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCFINANC                         DATA           DATE                                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFINANC                     SALDOBCO   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      SALDOLP   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      SALDOCR   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                  SALDOESTFIN   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                 SALDOESTREAL   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      SALDOCP   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    SALDOREAL   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                     SALDOFIN   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    VENDAREAL   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    RECEBREAL   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      CMVREAL   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    SALDOCHDV   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                     SALDODIN   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    SALDOAPLI   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                   RECEBREAL2   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                   RECEBREAL3   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                   RECEBREAL4   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                       AUXTMP    NUMBER(6,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                  VLVENDAPREV   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                   MARGEMPREV    NUMBER(8,4)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    CODFILIAL    VARCHAR2(2)                                                                      Sem descrição    CHAVE PRIMÁRIA (PK)                        —
PCFINANC                    DTGERACAO           DATE                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      SALDOCX   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    SALDOVALE   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC            SALDOEMPRESTATIVO   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC          SALDOEMPRESTPASSIVO   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                  SALDOCTRANS   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                   SALDOCRFOR   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC             SALDOINVESTATIVO   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC           SALDOINVESTPASSIVO   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC               SALDOADIANTFOR   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                 SALDOCREDCLI   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC            SALDOTITULOVENDOR   NUMBER(16,2)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                    CODROTINA    NUMBER(4,0)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                      CODFUNC    NUMBER(8,0)                                                                      Sem descrição            OPERACIONAL                        —
PCFINANC                SALDOCPMANUAL   NUMBER(16,2)                                Indica o saldo de contas a pagar manual.             OPERACIONAL                        —
PCFINANC           SALDOESTCONSIGVEND   NUMBER(16,2)                                  Saldo do estoque consignado de vendas.             OPERACIONAL                        —
PCFINANC                   SALDOREAL2   NUMBER(16,2)      Saldo real considerando saldo pendente conta a receber fornecedor.             OPERACIONAL                        —
PCFINANC                SALDOCPOUTROS   NUMBER(16,2)                    Saldo contas a pagar referente a outros fornecedores.            OPERACIONAL                        —
PCFINANC       LISTAFILIAISBANCOCAIXA VARCHAR2(4000) Lista das filiais vinculadas ao caixa / banco cadastradas na rotiina 524    CHAVE PRIMÁRIA (PK)                        —
PCFINANC PARMULTIFILIALCAIXABANCO3882    VARCHAR2(1)                       Status do parametro 3882 multifiliais caixa/banco.    CHAVE PRIMÁRIA (PK)                        —
PCFINANC   SALDOESTOQUECONSUMOINTERNO   NUMBER(16,2)                                      Saldo do estoque do consumo interno            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*