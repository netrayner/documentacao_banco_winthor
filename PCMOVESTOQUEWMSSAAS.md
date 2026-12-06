# 📊 Tabela: PCMOVESTOQUEWMSSAAS

### Estrutura de Colunas e Restrições

             Tabela        Coluna Tipo/Tamanho             Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCMOVESTOQUEWMSSAAS IDENTIFICADOR NUMBER(10,0)                   Identificador    CHAVE PRIMÁRIA (PK)                        —
PCMOVESTOQUEWMSSAAS     CODFILIAL  VARCHAR2(2)                   Código Filial    CHAVE PRIMÁRIA (PK)                        —
PCMOVESTOQUEWMSSAAS       CODPROD NUMBER(10,0)               Código do produto    CHAVE PRIMÁRIA (PK)                        —
PCMOVESTOQUEWMSSAAS       CODOPER  VARCHAR2(2) Tipo de Operação: Entrada/Saída            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS            QT NUMBER(20,6)            Quantidade do ajuste            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS        ORIGEM VARCHAR2(50)             Origem Movimentação            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS       NUMLOTE VARCHAR2(20)                  Número do lote            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS  DATAVALIDADE         DATE                Data de validade            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS   DATACRIACAO         DATE                 Data de criação            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS      DTCANCEL         DATE            Data de cancelamento            OPERACIONAL                        —
PCMOVESTOQUEWMSSAAS DTFINALIZACAO         DATE                   DTFINALIZACAO            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*