# 📊 Tabela: PCESTCR

### Estrutura de Colunas e Restrições

 Tabela                Coluna Tipo/Tamanho                                                     Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCESTCR              CODBANCO  NUMBER(4,0)                                               Código de banco ou caixa.    CHAVE PRIMÁRIA (PK)                        —
PCESTCR                CODCOB  VARCHAR2(4) Código da moeda (nessa tabela é representada por moeda e não cobrança).    CHAVE PRIMÁRIA (PK)                        —
PCESTCR                 VALOR NUMBER(16,2)                            Valor do saldo final padrao por conciliação.            OPERACIONAL                        —
PCESTCR       VALORCONCILIADO NUMBER(16,2)                                                        Valor Conciliado            OPERACIONAL                        —
PCESTCR         DTULTCONCILIA         DATE                                             Data da ultima conciliação.            OPERACIONAL                        —
PCESTCR VALORSALDOTOTALCONCIL NUMBER(16,2)                              Valor do novo saldo final por conciliação.            OPERACIONAL                        —
PCESTCR   VALORSALDOTOTALCOMP NUMBER(16,2)                              Valor do novo saldo final por compensação.            OPERACIONAL                        —
PCESTCR       VALORCOMPENSADO NUMBER(16,2)                                  Valor de saldo somente de compensados.            OPERACIONAL                        —
PCESTCR      DTULTCOMPENSACAO         DATE                                             Data da ultima compensação.            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*