# 📊 Tabela: PCPARCELANFE

### Estrutura de Colunas e Restrições

      Tabela       Coluna Tipo/Tamanho                            Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCPARCELANFE       DUPLIC NUMBER(10,0)                            Número da duplicata            OPERACIONAL                        —
PCPARCELANFE        PREST  VARCHAR2(2)                                      Prestação            OPERACIONAL                        —
PCPARCELANFE       DTVENC         DATE                             Data de vencimento            OPERACIONAL                        —
PCPARCELANFE        VALOR NUMBER(10,2)                             Valor da prestação            OPERACIONAL                        —
PCPARCELANFE NUMTRANSACAO NUMBER(10,0)                            Número da transação            OPERACIONAL                        —
PCPARCELANFE      TIPOMOV  VARCHAR2(1) Tipo de Movimentação (E = Entrada e S = Saída)            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*