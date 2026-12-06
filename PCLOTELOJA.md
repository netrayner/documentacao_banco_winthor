# 📊 Tabela: PCLOTELOJA

### Estrutura de Colunas e Restrições

    Tabela       Coluna Tipo/Tamanho                             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOTELOJA    CODFILIAL  VARCHAR2(2)                                Código da filial    CHAVE PRIMÁRIA (PK)                        —
PCLOTELOJA      CODPROD  NUMBER(6,0)                               Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCLOTELOJA      NUMLOTE VARCHAR2(15)                                  Número do lote    CHAVE PRIMÁRIA (PK)                        —
PCLOTELOJA           QT NUMBER(22,6)                                      Quantidade            OPERACIONAL                        —
PCLOTELOJA   DTULMOVSAI         DATE            Data da última movimentação de saída            OPERACIONAL                        —
PCLOTELOJA   DTULMOVENT         DATE          Data da última movimentação de entrada            OPERACIONAL                        —
PCLOTELOJA   DTVALIDADE         DATE                                Data de validade            OPERACIONAL                        —
PCLOTELOJA  QTBLOQUEADA NUMBER(22,6)                            Quantidade bloqueada            OPERACIONAL                        —
PCLOTELOJA  NUMTRANSENT NUMBER(10,0)                  Número da transação de entrada            OPERACIONAL                        —
PCLOTELOJA CODAGREGACAO VARCHAR2(20) Responsavel por armazenar o código de agregação            OPERACIONAL                        —
PCLOTELOJA DTFABRICACAO         DATE                      Data de fabricação do lote            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*