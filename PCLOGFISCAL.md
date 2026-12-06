# 📊 Tabela: PCLOGFISCAL

### Estrutura de Colunas e Restrições

     Tabela       Coluna   Tipo/Tamanho                              Descrição da Coluna Restrição (Constraint) Tabela Relacionada (Se FK)
PCLOGFISCAL         DATA           DATE                                Data de alteração            OPERACIONAL                        —
PCLOGFISCAL     REGISTRO    VARCHAR2(7) Registro de identificação da movimentação fiscal            OPERACIONAL                        —
PCLOGFISCAL       CODIGO   NUMBER(10,0)            Código de identificação do lançamento            OPERACIONAL                        —
PCLOGFISCAL    VALORALFA VARCHAR2(2000)                                       Valor novo            OPERACIONAL                        —
PCLOGFISCAL VALORALFAANT VARCHAR2(2000)                                   Valor anterior            OPERACIONAL                        —
PCLOGFISCAL       TABELA   VARCHAR2(30)                                   Nome da Tabela            OPERACIONAL                        —
PCLOGFISCAL       COLUNA   VARCHAR2(30)                                   Nome da Coluna            OPERACIONAL                        —
PCLOGFISCAL       DTSPED           DATE                          Data de geração do Sped            OPERACIONAL                        —
PCLOGFISCAL    CODFILIAL    VARCHAR2(2)                     Código da Filial da Operação            OPERACIONAL                        —
PCLOGFISCAL          OBS   VARCHAR2(30)                                Observação do Log            OPERACIONAL                        —
PCLOGFISCAL     DTMOVANT           DATE             Data de movimentação anterior ao log            OPERACIONAL                        —
PCLOGFISCAL    DTINICIAL           DATE               Data inicial da descrição anterior            OPERACIONAL                        —
PCLOGFISCAL      DTFINAL           DATE                 Data final da descrição anterior            OPERACIONAL                        —

---
*Documentação gerada automaticamente.*