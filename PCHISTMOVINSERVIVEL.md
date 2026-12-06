# 📊 Tabela: PCHISTMOVINSERVIVEL

### Estrutura de Colunas e Restrições

             Tabela               Coluna   Tipo/Tamanho                                                          Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCHISTMOVINSERVIVEL CODHISTMOVINSERVIVEL    NUMBER(6,0) Código identificador sequencial para historico de movimentação de inservível    CHAVE PRIMÁRIA (PK)                        —
PCHISTMOVINSERVIVEL     CODMOVINSERVIVEL    NUMBER(6,0)                    Código da movimentação que este registro de log se refere            OPERACIONAL                        —
PCHISTMOVINSERVIVEL           DTREGISTRO           DATE                                                Data de registro do histórico            OPERACIONAL                        —
PCHISTMOVINSERVIVEL               ROTINA   VARCHAR2(50)                                  Nome da rotina que foi executado a operação            OPERACIONAL                        —
PCHISTMOVINSERVIVEL              USUARIO   VARCHAR2(30)                                      Nome do usuário que realizou a operação            OPERACIONAL                        —
PCHISTMOVINSERVIVEL          EQUIPAMENTO   VARCHAR2(70)                         Nome do equipamento de onde foi realizado a operação            OPERACIONAL                        —
PCHISTMOVINSERVIVEL              SALDOKG   NUMBER(12,6)                                                Novo saldo de Carcaça em (KG)            OPERACIONAL                        —
PCHISTMOVINSERVIVEL           SALDOKGANT   NUMBER(12,6)                                            Saldo anterior de Carcaça em (KG)            OPERACIONAL                        —
PCHISTMOVINSERVIVEL              SALDOVL   NUMBER(18,6)                                            Novo saldo de Carcaça em Valor R$            OPERACIONAL                        —
PCHISTMOVINSERVIVEL           SALDOVLANT   NUMBER(18,6)                                        Saldo anterior de Carcaça em Valor R$            OPERACIONAL                        —
PCHISTMOVINSERVIVEL            HISTORICO VARCHAR2(1000)                                               Historico do que foi realizado            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*