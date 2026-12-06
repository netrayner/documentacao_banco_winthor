# 📊 Tabela: PCCONTRATOCAMBIO

### Estrutura de Colunas e Restrições

          Tabela             Coluna  Tipo/Tamanho                               Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCCONTRATOCAMBIO        NUMCONTRATO  VARCHAR2(20)                      Número do contrato de câmbio    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOCAMBIO         DTCONTRATO          DATE                        Data do contrato de câmbio            OPERACIONAL                        —
PCCONTRATOCAMBIO       TIPOCONTRATO   NUMBER(3,0)                                  Tipo do contrato            OPERACIONAL                        —
PCCONTRATOCAMBIO           CODBANCO  NUMBER(10,0)                                   Código do banco    CHAVE PRIMÁRIA (PK)                        —
PCCONTRATOCAMBIO       CODCORRETORA   NUMBER(6,0)                     Código da corretora de cãmbio            OPERACIONAL                        —
PCCONTRATOCAMBIO   MOEDAESTRANGEIRA   NUMBER(6,0)                       Código da moeda estrangeira            OPERACIONAL                        —
PCCONTRATOCAMBIO           TXCAMBIO  NUMBER(18,6)                                    Taxa de câmbio            OPERACIONAL                        —
PCCONTRATOCAMBIO   DTPREVLIQUIDACAO          DATE                     Data prevista para liquidação            OPERACIONAL                        —
PCCONTRATOCAMBIO         OBSERVACAO VARCHAR2(200)                                       Observações            OPERACIONAL                        —
PCCONTRATOCAMBIO             DTCANC          DATE        Data de cancelamento do contrato de câmbio            OPERACIONAL                        —
PCCONTRATOCAMBIO              IBANC  VARCHAR2(20)    Código iBanc da banco destinado para deposito.            OPERACIONAL                        —
PCCONTRATOCAMBIO          CODFORNEC   NUMBER(6,0) Código do fornecedor que vai receber o pagamento.            OPERACIONAL                        —
PCCONTRATOCAMBIO              PRACA  VARCHAR2(20)                            Identificação da praça            OPERACIONAL                        —
PCCONTRATOCAMBIO IDCONTROLEEMBARQUE  VARCHAR2(20)             Identificação no Controle de Embarque            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*